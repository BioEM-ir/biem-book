export function chain(g,m,weak){
 const gj=Array.from({length:6},(_,i)=>weak&&i===2?.05*g:g);
 let v=[-20],a=[],b=[];
 for(let i=0;i<6;i++){
  const left=gj[i],right=gj[i+1]||0,den=m+left+right-left*(a[i-1]||0);
  a[i]=right/den;b[i]=(-85*m+left*(i?b[i-1]:-20))/den
 }
 for(let i=5;i>=0;i--)v[i+1]=b[i]+a[i]*(v[i+2]||0);
 return v
}

export function dipole(x,y,p,sigma){
 return 1000*p*y/(4*Math.PI*sigma*Math.pow(x*x+y*y,1.5))
}
