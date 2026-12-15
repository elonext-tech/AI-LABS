// Orthographic projection of the three nested leaves of the EloNext mark.
(()=>{
 const canvas=document.querySelector('canvas'),ctx=canvas.getContext('2d');
 if(!ctx){canvas.hidden=true;return}
 function draw(){
  const scale=Math.min(devicePixelRatio,2)*canvas.clientWidth/480;
  if(!scale)return;
  canvas.width=Math.round(480*scale);canvas.height=Math.round(380*scale);
  ctx.setTransform(scale,0,0,scale,240*scale,246*scale);
  function line(points,color,width=1){
   ctx.beginPath();
   points.forEach(([x,y])=>ctx.lineTo(x,y));
   ctx.strokeStyle=color;ctx.lineWidth=width;ctx.stroke()
  }
  for(let i=-5;i<=5;i++){
   const x=i*36;
   line([[x-120,60+x/2],[x+120,-60+x/2]],'#252525');
   line([[x-120,-60-x/2],[x+120,60-x/2]],'#252525')
  }
  for(let layer=0;layer<3;layer++){
   const y=-layer*66,ink=['#909090','#5688ed','#ededed'][layer];
   for(let i=8;i>=0;i--){
    const corners=[[-180,y+i],[0,y+i+90],[180,y+i],[0,y+i-90],[-180,y+i]];
    line(corners,i===0?ink:'#525252',1.35);
    ctx.fillStyle=['#161616','#214ca8','#202020'][layer];ctx.fill()
   }
   for(let i=-80;i<=80;i+=5)line([[i-82,y+i/2+41],[i+82,y+i/2-41]],layer===2?'#525252':ink,.75);
   if(layer===2)for(const i of [-42,0,42]){
    const w=i?51:32;
    line([[i-51,y+i/2+25.5],[i+w,y+i/2-w/2]],'#f5f5f5',13)
   }
  }
 }
 // Redraw once per frame and only when the size changes: resizing the canvas inside
 // the observer callback would otherwise trigger another observation (loop warning).
 let size=0,frame=0;
 new ResizeObserver(()=>{
  cancelAnimationFrame(frame);
  frame=requestAnimationFrame(()=>{if(canvas.clientWidth!==size){size=canvas.clientWidth;draw()}})
 }).observe(canvas)
})();
