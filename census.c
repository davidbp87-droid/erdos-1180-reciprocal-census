#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <math.h>
static int ipow_limit(int p,int den){int m=(int)pow((double)p,1.0/den);while(1){long long v=1;for(int i=0;i<den;i++)v*=m+1;if(v<=p)m++;else break;}while(1){long long v=1;for(int i=0;i<den;i++)v*=m;if(v>p)m--;else break;}return m;}
static long popcnt(uint64_t*a,int W){long s=0;for(int i=0;i<W;i++)s+=__builtin_popcountll(a[i]);return s;}
int main(int argc,char**argv){
 if(argc!=5){fprintf(stderr,"usage: census den lo hi outfile\n");return 2;}
 int den=atoi(argv[1]),lo=atoi(argv[2]),hi=atoi(argv[3]);
 char *comp=calloc(hi+1,1);comp[0]=comp[1]=1;
 for(int i=2;(long long)i*i<=hi;i++)if(!comp[i])for(int j=i*i;j<=hi;j+=i)comp[j]=1;
 FILE*f=fopen(argv[4],"w"); if(!f)return 3;
 fprintf(f,"p,m,h,sizes\n");
 int maxW=(hi+63)/64;
 uint64_t *cur=malloc(maxW*8),*nxt=malloc(maxW*8),*cur2=malloc((2*maxW+2)*8),*cum=malloc(maxW*8);
 int mmax=ipow_limit(hi,den)+2; int *S=malloc(mmax*sizeof(int)); int *inv=malloc(mmax*sizeof(int));
 long done=0;
 for(int p=lo;p<=hi;p++){
  if(p<3||comp[p])continue;
  int m=ipow_limit(p,den); int W=(p+63)/64;
  inv[1]=1; for(int i=2;i<=m;i++)inv[i]=(long long)(p-p/i)*inv[p%i]%p;
  for(int i=1;i<=m;i++)S[i-1]=inv[i];
  memset(cur,0,W*8); cur[0]=1; memset(cum,0,W*8);
  long sizes[32]; int h=0;
  while(1){
   h++; memset(nxt,0,W*8);
   if(h==1){for(int i=0;i<m;i++)nxt[S[i]/64]|=1ULL<<(S[i]%64);}
   else if(h==2){
     for(int i=0;i<m;i++)for(int j=i;j<m;j++){int r=S[i]+S[j]; if(r>=p)r-=p; nxt[r/64]|=1ULL<<(r%64);}
   } else if(h==3 && den==3){
     for(int i=0;i<m;i++)for(int j=i;j<m;j++){int sij=S[i]+S[j]; if(sij>=p)sij-=p;
       for(int l=j;l<m;l++){int r=sij+S[l]; if(r>=p)r-=p; nxt[r/64]|=1ULL<<(r%64);}}
   } else {
     // cur2 = cur repeated, bits [0,2p)
     memset(cur2,0,(2*W+2)*8); memcpy(cur2,cur,W*8);
     for(int r=0;r<p;r++) if(cur[r/64]>>(r%64)&1ULL){int q=r+p;cur2[q/64]|=1ULL<<(q%64);}
     for(int si=0;si<m;si++){
       int s=S[si];
       for(int i=0;i<W;i++){
         int pos=i*64-s+p; int w=pos/64,off=pos%64;
         uint64_t v=cur2[w]>>off; if(off)v|=cur2[w+1]<<(64-off);
         nxt[i]|=v;
       }
       if((si&7)==7 || si==m-1){
         uint64_t last=nxt[W-1]; int excess=W*64-p; if(excess)nxt[W-1]&=~0ULL>>(excess);
         if(popcnt(nxt,W)==p){nxt[W-1]=last; break;}
         nxt[W-1]=last;
       }
     }
   }
   int excess=W*64-p; if(excess)nxt[W-1]&=~0ULL>>(excess);
   for(int i=0;i<W;i++)cum[i]|=nxt[i]; long sz=popcnt(cum,W); sizes[h-1]=sz;
   memcpy(cur,nxt,W*8);
   if(sz==p)break;
   if(h>30){fprintf(stderr,"h>30 p=%d\n",p);return 4;}
  }
  fprintf(f,"%d,%d,%d,",p,m,h);
  for(int i=0;i<h;i++)fprintf(f,"%s%ld",i?";":"",sizes[i]);
  fprintf(f,"\n");
  if(++done%2000==0){fflush(f);fprintf(stderr,"den%d p=%d done=%ld\n",den,p,done);}
 }
 fclose(f); return 0;
}
