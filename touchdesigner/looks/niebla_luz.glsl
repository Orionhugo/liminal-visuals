// LOOK 2 · Niebla con luz — una fuente cálida que atraviesa la niebla. uP: x=tiempo y=semilla z=calidez w=intensidad
uniform vec4 uP;
out vec4 fragColor;
//@COMUN
void main(){
  vec2 uv=vUV.st; float asp=uTDOutputInfo.res.z/uTDOutputInfo.res.w;
  vec2 p=(uv-.5)*vec2(asp,1.);
  float t=uP.x*0.035;
  vec2 o=vec2(uP.y*3.1, uP.y*1.7);
  float niebla=fbm(p*2.2+vec2(t,t*.3)+o)*.6 + fbm(p*5.5-vec2(t*1.6,0.)+o)*.4;
  vec2 c=vec2(.06*sin(uP.y*2.), .08);
  float d=length((p-c)*vec2(1.7,.62));
  float luz=exp(-d*d*8.);
  float haz=luz*(.35+.95*niebla);
  vec3 oscuro=vec3(.03,.04,.036), nieblac=vec3(.16,.20,.18);
  vec3 calida=mix(vec3(.80,.82,.74), vec3(.98,.70,.40), uP.z);
  vec3 col=oscuro+nieblac*niebla*.65;
  col=mix(col, calida, clamp(haz*1.05*uP.w,0.,1.));
  fragColor=TDOutputSwizzle(vec4(col,1.));
}
