/* SPDX-License-Identifier: GPL-3.0-only */
/* Original expressive wavetable banks, sixteen-partial full frames and eight-partial
 * low mip. Existing voice state only. Smooth position and bank changes.
 * Band-limit transitions happen before each mip's highest harmonic reaches Nyquist. */
#include "sillage_wt_frames.h"
/* Cached in the existing per-track engine union: no new global buffers. */
typedef struct {uint32_t quarter,cycle,inc,phase,tick;int16_t rate;uint8_t div,playing;uint32_t drift_phase[NVOICE];int16_t drift_q20[NVOICE];} wt_part_t;
static uint32_t beat_samples(void);
static uint32_t div_samples(uint32_t div);
static void wt_block(track_t *t){
 wt_part_t *w=eng_part(t);int32_t rate=t->p[P_E2];
 if(rate>=0){w->playing=0;return;}
 uint32_t quarter=beat_samples(),sd=(uint32_t)t->p[P_SDIV]%10u;
 if(!w->cycle || w->quarter!=quarter || w->rate!=rate || w->div!=sd){
  static const uint8_t ds[]={9,8,7,6,0,1,4,2,5,3};
  static const uint16_t ticks[]={48,24,12,6,16,8,96,192,384,768};
  uint32_t d=ds[clamp(-rate-1,0,9)];
  w->cycle=ticks[d]%ticks[sd]?div_samples(d):ticks[d]/ticks[sd]*div_samples(sd);
  if(!w->cycle)w->cycle=1;
  uint32_t q=0xFFFFFFFFu/w->cycle,r=0xFFFFFFFFu%w->cycle;
  w->inc=q*CTL+(r*CTL+CTL)/w->cycle;
  w->quarter=quarter;w->rate=(int16_t)rate;w->div=(uint8_t)sd;
 }
 if(song.playing && (!w->playing || song.tick<w->tick))w->phase=0;
 else w->phase+=w->inc;
 w->tick=song.tick;w->playing=(uint8_t)song.playing;
}
static inline int32_t wt_read(const int16_t *wave,uint32_t ph,uint32_t bits){
 uint32_t shift=32u-bits,i=ph>>shift,mask=(1u<<bits)-1u;
 int32_t a=wave[i],b=wave[(i+1u)&mask];
 return a+(((b-a)*(int32_t)((ph>>(shift-15u))&32767u))>>15);
}
static inline int32_t wt_frame(uint32_t bank,uint32_t frame,uint32_t ph){return wt_read(WT_FRAMES[bank][frame],ph,8);}
static inline int32_t wt_sample_bank(uint32_t bank,uint32_t ph,uint32_t pos){
 uint32_t f=pos>>15,g=f+1u<WT_NFRAMES?f+1u:f;
 int32_t a=wt_frame(bank,f,ph),b=wt_frame(bank,g,ph);
 return a+(((b-a)*(int32_t)(pos&32767u))>>15);
}
static inline int32_t wt_low_sample(uint32_t bank,uint32_t ph,uint32_t pos){
 uint32_t f=pos>>15,g=f+1u<WT_NFRAMES?f+1u:f;
 int32_t a=wt_read(WT_LOW_FRAMES[bank][f],ph,6),b=wt_read(WT_LOW_FRAMES[bank][g],ph,6);
 return a+(((b-a)*(int32_t)(pos&32767u))>>15);
}
static inline int32_t wt_tone(uint32_t bank,uint32_t ph,uint32_t pos,uint32_t mode,int32_t mix){
 if(mode==0u)return wt_sample_bank(bank,ph,pos);
 int32_t low=wt_low_sample(bank,ph,pos);
 if(mode==1u){int32_t high=wt_sample_bank(bank,ph,pos);return high+mulq15(low-high,mix);}
 return low;
}
static void wt_note_on(track_t *t,voice_t *v){
 wt_part_t *w=eng_part(t);uint32_t vi=(uint32_t)(v-t->v);
 w->drift_phase[vi]=(vi+1u)*2654435761u+(uint32_t)v->note*2246822519u;w->drift_q20[vi]=0;
 v->s[0]=v->s[1]=0;v->s[2]=(int32_t)t->p[P_E1]*(WT_NFRAMES-1u)*32768/127;
 v->s[3]=v->s[4]=t->p[P_E0];v->s[5]=256;v->ph[1]=v->ph[0];v->ph[2]=v->ph[0]>>1;v->s[6]=v->s[7]=0;
}
/* Split Q20 multiplication stays within signed 32-bit even at the highest pitches. */
static inline int32_t wt_drift_delta(uint32_t inc,int32_t drift){
 return (((int32_t)(inc>>16)*drift)>>4)+(((int32_t)(inc&65535u)*drift)>>20);
}
static void wt_render(track_t *t,voice_t *v,int32_t *out,uint32_t n,const vmod_t *m){
 const int16_t *p=t->p;uint32_t bank=(uint32_t)p[P_E0]%WT_NBANKS,ph=v->ph[0],inc=m->inc;
 wt_part_t *w=eng_part(t);uint32_t vi=(uint32_t)(v-t->v);
 int32_t drift0=w->drift_q20[vi],drift1=0;
 if(p[P_WT_DRIFT]){int32_t amount=clamp(p[P_WT_DRIFT],0,127);
  drift1=mulq15(sine_i(w->drift_phase[vi]),(amount*amount*116)>>7);
 }
 /* Independent slow periods, approximately 0.06..0.10 Hz, independent of table RATE. */
 w->drift_phase[vi]+=(LFO_INC[8u+(vi&7u)]>>CTL_LOG2)*n;
 w->drift_q20[vi]=(int16_t)drift1;
 int32_t di0=wt_drift_delta(inc,drift0),di1=wt_drift_delta(inc,drift1);
 uint32_t subph=v->ph[2];
 int32_t sub0=v->s[6],fold0=v->s[7],sub1=clamp(p[P_WT_SUB],0,127)*129,fold1=clamp(p[P_WT_FOLD],0,127)*129;
 /* Limit nonlinear shaping on high notes, without extra oversampling buffers. */
 int32_t foldlimit=inc<(1u<<25)?32767:inc<0x08000000u?(int32_t)((0x08000000u-inc)/3072u):0;
 foldlimit=clamp(foldlimit,0,32767);
 int32_t old=v->s[2],pos=(p[P_E1]<<8)+(m->shape-(64<<8));
 if(p[P_E3]){uint32_t phase=p[P_E2]<0?((wt_part_t*)eng_part(t))->phase:v->ph[1];pos+=mulq15(sine_i(phase),p[P_E3]<<8);}
 pos+=(m->envq15*p[P_E7])>>6;
 pos=clamp(pos,0,127<<8)*((WT_NFRAMES-1u)*128u)/127;
 if(p[P_E2]>=0)v->ph[1]+=(LFO_INC[p[P_E2]&127]>>CTL_LOG2)*n;
 if(bank!=(uint32_t)v->s[4]){v->s[3]=v->s[4];v->s[4]=(int32_t)bank;v->s[5]=0;}
 uint32_t from=(uint32_t)v->s[3],fade=(uint32_t)v->s[5];
 uint32_t mode;int32_t bandmix=0;
 if(inc<0x05555555u)mode=0;
 else if(inc<0x08000000u){mode=1;bandmix=(int32_t)(((inc-0x05555555u)*3u)>>12);}
 else if(inc<0x0CCCCCCDu)mode=2;
 else if(inc<0x10000000u){mode=3;bandmix=(int32_t)(((inc-0x0CCCCCCDu)*5u)>>13);}
 else{mode=4;bandmix=32767;}
 bandmix=clamp(bandmix,0,32767);
 int32_t cut=(p[P_E4]<<8)+m->cutoff+((v->pitch16-60*16)*64>>4);
 int32_t ic1=v->s[0],ic2=v->s[1],drive=32768+p[P_E6]*512;
 tsvf_t flt;tsvf_coef(&flt,cut,p[P_E5]);
 for(uint32_t i=0;i<n;i++){
  uint32_t at=(uint32_t)(old+((pos-old)*(int32_t)(i+1u)>>CTL_LOG2));
  int32_t s=mode<4u?wt_tone(bank,ph,at,mode,bandmix):0;
  if(fade<256u){++fade;if(mode<4u){int32_t was=wt_tone(from,ph,at,mode,bandmix);s=was+(((s-was)*(int32_t)fade)>>8);}}
  if(mode>=3u){int32_t base=mulq15(sine_i(ph),15000);s+=mulq15(base-s,bandmix);}
  int32_t fold=fold0+((fold1-fold0)*(int32_t)(i+1u)>>CTL_LOG2);
  fold=mulq15(fold,foldlimit);
  if(fold){
   /* At most one gentle reflection; half wet maximum, no extreme folding. */
   int32_t shaped=s+mulq15(s,fold*3);
   if(shaped>15000)shaped=30000-shaped;
   else if(shaped< -15000)shaped=-30000-shaped;
   s+=mulq15(shaped-s,fold);
  }
  int32_t sub=sub0+((sub1-sub0)*(int32_t)(i+1u)>>CTL_LOG2);
  if(sub){int32_t bass=mulq15(sine_i(subph),15000);s=mulq15(s,32767-(sub>>1))+mulq15(bass,sub);}
  uint32_t drifting_inc=inc+(uint32_t)(di0+((di1-di0)*(int32_t)(i+1u)>>CTL_LOG2));
  subph+=drifting_inc>>1;
  ph+=drifting_inc;s*=2;
  if(p[P_E6])s=softclip(((s>>2)*(drive>>2))>>11);
  s=soft_knee(tsvf_lp(&flt,s>>1,&ic1,&ic2),16000)*2;
  out[i]+=voice_amp2(s,m,i);
 }
 v->ph[0]=ph;v->s[0]=ic1;v->s[1]=ic2;v->s[2]=pos;v->s[5]=(int32_t)fade;v->ph[2]=subph;v->s[6]=sub1;v->s[7]=fold1;
}
static const preset_t WT_PRESETS[]={
 {"WT MORPH PAD",{3,34,24,36,112,12,0,14},{72,80,112,96},10,0,FX(0,8,0,18),TAG(PT_PAD)},
 {"WT DIGI BASS",{0,70,20,0,84,20,6,-18},{0,66,42,25},30,1,FX(0,0,0,0),TAG(PT_BASS)},
 {"WT SILK LEAD",{0,42,40,9,109,12,3,22},{5,72,100,38},9,1,FX(0,0,12,8),TAG(PT_LEAD)},
 {"WT BELL PICK",{2,96,24,0,120,8,0,-28},{0,95,0,68},16,0,FX(0,0,15,12),TAG(PT_PLUCK)},
 {"WT VOX PAD",{1,12,25,16,117,6,0,20},{4,80,127,28},0,0,FX(0,12,0,10),TAG(PT_KEYS)},
 {"WT INIT",{0,0,32,0,110,0,0,0},{0,60,127,28},0,0,FX(0,0,0,0),TAG(PT_KEYS)},
};
static const engine_t ENG_WAVETABLE={
 .name="WAVETABLE",.page_title={"WAVETABLE","FILTER"},
 .edit={
  {"TABLE",WT_NAMES,0,WT_NBANKS-1u,0,F_ENUM,0},{"POSITION",0,0,127,0,F_PCT,0},
  {"RATE",0,-10,127,32,F_WTRATE,0},{"DEPTH",0,0,127,0,F_PCT,0},
  {"CUTOFF",0,0,127,110,F_CUTOFF,0},{"RES",0,0,127,0,F_PCT,0},
  {"DRIVE",0,0,127,0,F_PCT,0},{"ENV",0,-64,63,0,F_BIPCT,0}
 },.presets=WT_PRESETS,.npresets=NELEM(WT_PRESETS),
 .note_on=wt_note_on,.render=wt_render,.block=wt_block,.knob={P_E0,P_E1,P_E4,P_E5},.keep=0
};
