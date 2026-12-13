'use strict';
(()=>{
 const canvas=document.querySelector('canvas');
 const gl=canvas.getContext('webgl',{alpha:false,antialias:false,preserveDrawingBuffer:true});
 if(!gl){canvas.hidden=true;return}
 const program=gl.createProgram();
 function attach(type,src){
  const shader=gl.createShader(type);
  gl.shaderSource(shader,src);
  gl.compileShader(shader);
  if(!gl.getShaderParameter(shader,gl.COMPILE_STATUS))throw Error(gl.getShaderInfoLog(shader));
  gl.attachShader(program,shader);
 }
 try{
 attach(gl.VERTEX_SHADER,'attribute vec2 point; varying vec2 uv; void main(){uv=point*.5+.5;gl_Position=vec4(point,0.,1.); }');
 attach(gl.FRAGMENT_SHADER,`precision highp float;
 varying vec2 uv;
 uniform vec2 tilt;
 vec3 rim(vec2 p, vec2 center,float radius,vec3 color,float power){
   vec2 delta=p-center;
   float d=length(delta)-radius;
   vec3 n=normalize(vec3(delta,sqrt(max(.00001,radius*radius-dot(delta,delta)))));
   float f=pow(1.-n.z,4.);
   float halo=exp(-abs(d)*13.)*.43+exp(-abs(d)*43.)*.29;
   float edge=exp(-abs(d)*530.)*.55;
   return color*power*(halo+edge+step(d,0.)*f*.35);
 }
 void main(){
   vec2 p=vec2(uv.x,1.-uv.y);
   float x=p.x;
   vec3 col=vec3(.025,.027,.085);
   col+=rim(p+tilt*.007,vec2(-.49,1.52),1.322,vec3(.22,.18,.78),.6*(1.-smoothstep(.04,.31,x)));
   col+=rim(p-tilt*.012,vec2(.65,2.12),1.47,vec3(.32,.22,1.),.65);
   vec2 r=p+tilt*.015;
   vec2 center=vec2(.365,-.355);
   float dist=abs(length(r-center)-.886);
   col+=rim(r,center,.886,vec3(.26,.31,1.),.68*smoothstep(.47,1.,x));
   col+=vec3(.22,.25,.85)*exp(-dist*8.)*smoothstep(.52,1.,x);
   col+=vec3(.18,.13,.54)*exp(-length((p-vec2(.22,.56))*vec2(3.,6.)));
   col+=.013*(fract(sin(dot(gl_FragCoord.xy,vec2(12.9898,78.233)))*43758.5453)-.5);
   gl_FragColor=vec4(col,1.);
 }`);
 gl.linkProgram(program);
 if(!gl.getProgramParameter(program,gl.LINK_STATUS))throw Error(gl.getProgramInfoLog(program));
 }catch(error){canvas.hidden=true;console.warn(error.message);return}
 gl.useProgram(program);
 gl.bindBuffer(gl.ARRAY_BUFFER,gl.createBuffer());
 gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([-1,-1,3,-1,-1,3]),gl.STATIC_DRAW);
 const point=gl.getAttribLocation(program,'point'),tilt=gl.getUniformLocation(program,'tilt');
 gl.enableVertexAttribArray(point);gl.vertexAttribPointer(point,2,gl.FLOAT,false,0,0);
 let x=0,y=0,pending=false;
 function paint(){
  pending=false;
  gl.uniform2f(tilt,x,y);gl.drawArrays(gl.TRIANGLES,0,3)
 }
 function resize(){
  const scale=Math.min(1.25,devicePixelRatio,1800/canvas.clientWidth);
  canvas.width=canvas.clientWidth*scale;canvas.height=canvas.clientHeight*scale;
  gl.viewport(0,0,canvas.width,canvas.height);paint()
 }
 resize();window.addEventListener('resize',resize);
 canvas.addEventListener('webglcontextlost',()=>{canvas.hidden=true});
 const reduce=matchMedia('(prefers-reduced-motion: reduce)');
 window.addEventListener('pointermove',e=>{
  if(reduce.matches||e.pointerType!=='mouse'||scrollY>canvas.height)return;
  x=e.clientX/innerWidth-.5;y=e.clientY/innerHeight-.5;
  if(!pending){pending=true;requestAnimationFrame(paint)}
 })
})();
