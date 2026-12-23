/* Breakout local search for Erdős #160 colourings.
 * Weighted bad-AP cost; best-move recolouring; weights of bad APs
 * incremented at local optima. Usage: bls N k seconds seed
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>

static int N,K,naps;
static int *col, (*aps)[4], *ap_bad, *weight;
static int **pos_aps,*pos_naps;
static unsigned long long rs;
static unsigned rng(void){rs^=rs<<13;rs^=rs>>7;rs^=rs<<17;return (unsigned)(rs>>32);}
static int ap_is_bad(int idx){
    int c0=col[aps[idx][0]],c1=col[aps[idx][1]],c2=col[aps[idx][2]],c3=col[aps[idx][3]];
    int d=1+(c1!=c0)+(c2!=c0&&c2!=c1)+(c3!=c0&&c3!=c1&&c3!=c2);
    return d<3;
}
int main(int argc,char**argv){
    N=atoi(argv[1]);K=atoi(argv[2]);double secs=atof(argv[3]);
    rs=strtoull(argv[4],NULL,10)*2654435761ULL+99991;
    aps=malloc(sizeof(int[4])*N*N);naps=0;
    for(int d=1;1+3*d<=N;d++)for(int a=0;a+3*d<N;a++){
        aps[naps][0]=a;aps[naps][1]=a+d;aps[naps][2]=a+2*d;aps[naps][3]=a+3*d;naps++;}
    pos_aps=malloc(sizeof(int*)*N);pos_naps=calloc(N,sizeof(int));
    for(int i=0;i<naps;i++)for(int j=0;j<4;j++)pos_naps[aps[i][j]]++;
    for(int i=0;i<N;i++){pos_aps[i]=malloc(sizeof(int)*pos_naps[i]);pos_naps[i]=0;}
    for(int i=0;i<naps;i++)for(int j=0;j<4;j++){int p=aps[i][j];pos_aps[p][pos_naps[p]++]=i;}
    col=malloc(sizeof(int)*N);ap_bad=malloc(sizeof(int)*naps);weight=malloc(sizeof(int)*naps);
    int *tabu=calloc(N*K,sizeof(int)),*best_col=malloc(sizeof(int)*N);
    struct timespec t0;clock_gettime(CLOCK_MONOTONIC,&t0);
    int global_best=1<<30;long long steps=0;int restarts=0;
    while(1){
        struct timespec tn;clock_gettime(CLOCK_MONOTONIC,&tn);
        double el=(tn.tv_sec-t0.tv_sec)+(tn.tv_nsec-t0.tv_nsec)/1e9;
        if(el>secs)break;
        restarts++;
        for(int i=0;i<N;i++)col[i]=rng()%K;
        for(int i=0;i<naps;i++){weight[i]=1;ap_bad[i]=ap_is_bad(i);}
        memset(tabu,0,sizeof(int)*N*K);
        int cost=0;for(int i=0;i<naps;i++)cost+=ap_bad[i];
        long long since_best=0;
        for(long long step=0;step<5000000;step++,steps++){
            if(cost<global_best){global_best=cost;memcpy(best_col,col,sizeof(int)*N);
                fprintf(stderr,"t=%.2f restart=%d step=%lld cost=%d\n",el,restarts,step,cost);
                if(cost==0)goto done;}
            if((step&4095)==0){struct timespec tn2;clock_gettime(CLOCK_MONOTONIC,&tn2);
                if((tn2.tv_sec-t0.tv_sec)+(tn2.tv_nsec-t0.tv_nsec)/1e9>secs)goto done;}
            if(++since_best>25000){
                /* iterated local search: perturb global best */
                memcpy(col,best_col,sizeof(int)*N);
                int r=2+rng()%7;
                for(int q=0;q<r;q++)col[rng()%N]=rng()%K;
                for(int i=0;i<naps;i++){weight[i]=1;ap_bad[i]=ap_is_bad(i);}
                cost=0;for(int i=0;i<naps;i++)cost+=ap_bad[i];
                memset(tabu,0,sizeof(int)*N*K);
                since_best=0;
            }
            if(cost<global_best+0)since_best=0;
            /* evaluate all moves */
            int best_delta=1<<30,best_pos=-1,best_c=-1,ties=0;
            for(int pos=0;pos<N;pos++){
                int old=col[pos];
                /* only positions in some bad AP can improve; skip others unless random */
                int inbad=0;
                for(int t=0;t<pos_naps[pos];t++)if(ap_bad[pos_aps[pos][t]]){inbad=1;break;}
                if(!inbad)continue;
                for(int c=0;c<K;c++){
                    if(c==old)continue;
                    col[pos]=c;int delta=0;
                    for(int t=0;t<pos_naps[pos];t++){int ai=pos_aps[pos][t];
                        delta+=weight[ai]*(ap_is_bad(ai)-ap_bad[ai]);}
                    col[pos]=old;
                    if(tabu[pos*K+c]>step && delta>=0)continue;
                    if(delta<best_delta){best_delta=delta;best_pos=pos;best_c=c;ties=1;}
                    else if(delta==best_delta && rng()%(++ties)==0){best_pos=pos;best_c=c;}
                }
            }
            if(best_pos<0)break;
            if(best_delta>=0){
                /* breakout: increment weights of bad APs */
                for(int i=0;i<naps;i++)if(ap_bad[i])weight[i]++;
                if(rng()%100<5){best_pos=rng()%N;best_c=rng()%K;}
            }
            int old=col[best_pos];
            if(best_c==old)continue;
            col[best_pos]=best_c;
            for(int t=0;t<pos_naps[best_pos];t++){int ai=pos_aps[best_pos][t];
                int nb=ap_is_bad(ai);cost+=nb-ap_bad[ai];ap_bad[ai]=nb;}
            tabu[best_pos*K+old]=step+7+rng()%15;
            if(cost<global_best)since_best=0;
        }
    }
done:
    printf("N=%d k=%d naps=%d best_cost=%d restarts=%d steps=%lld\n",N,K,naps,global_best,restarts,steps);
    {
        char fn[128];snprintf(fn,sizeof fn,"best_bls_N%d_k%d.txt",N,K);
        FILE*f=fopen(fn,"w");
        for(int i=0;i<N;i++)fprintf(f,"%d%c",best_col[i],i+1==N?'\n':' ');
        fclose(f);printf("witness %s\n",fn);
    }
    return global_best==0?0:2;
}
