export const edges=Array.from({length:5},(_,a)=>Array.from({length:4-a},(_,i)=>[a,a+i+1])).flat();
export function solve(known,unknown){
 if(!Number.isInteger(known)||!Number.isInteger(unknown)||known<0||unknown<0||known>1023||unknown>1023||(known&unknown))throw Error('Invalid disjoint conflict masks');
 const size=m=>m.toString(2).replaceAll('0','').length;
 const edgeMask=m=>edges.reduce((v,[a,b],i)=>v+((m&(1<<a))&&(m&(1<<b))?(1<<i):0),0);
 function best(graph){let selected=0;for(let m=1;m<32;m++)if(!(edgeMask(m)&graph)&&size(m)>size(selected))selected=m;return selected;}
 const optimistic=best(known),robust=best(known|unknown),risk=edgeMask(optimistic)&unknown;
 return {optimistic,robust,optimisticCount:size(optimistic),robustCount:size(robust),witness:risk&-risk};
}
