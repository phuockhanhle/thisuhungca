// thoi diem muc loang toi tung diem: Dijkstra tren giay, giay tham khong deu
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
typedef struct{float t;int i;}N; static N*h;static int n;
static void push(float t,int i){int k=n++;while(k){int p=(k-1)/2;if(h[p].t<=t)break;h[k]=h[p];k=p;}h[k].t=t;h[k].i=i;}
static N pop(){N r=h[0],x=h[--n];int k=0;for(;;){int c=2*k+1;if(c>=n)break;if(c+1<n&&h[c+1].t<h[c].t)c++;if(h[c].t>=x.t)break;h[k]=h[c];k=c;}h[k]=x;return r;}
int main(int c,char**v){int W=atoi(v[1]),H=atoi(v[2]);size_t S=(size_t)W*H;float*T=malloc(S*4),*V=malloc(S*4);
 FILE*f=fopen(v[3],"rb");if(fread(T,4,S,f)!=S||fread(V,4,S,f)!=S)return 1;fclose(f);h=malloc(sizeof(N)*(S*9+8));
 for(size_t i=0;i<S;i++)if(T[i]<1e8f)push(T[i],i);
 int dx[]={1,-1,0,0,1,1,-1,-1},dy[]={0,0,1,-1,1,-1,1,-1};
 while(n){N q=pop();if(q.t>T[q.i])continue;int x=q.i%W,y=q.i/W;for(int k=0;k<8;k++){int a=x+dx[k],b=y+dy[k];if(a<0||b<0||a>=W||b>=H)continue;int j=b*W+a;
  float ex=dx[k]*1.f,ey=dy[k]*(dy[k]<0?.42f:.75f);float t=q.t+sqrtf(ex*ex+ey*ey)*2.f/(V[q.i]+V[j]);if(t<T[j]){T[j]=t;push(t,j);}}}
 f=fopen(v[4],"wb");fwrite(T,4,S,f);fclose(f);}
