// LOOK 3 · Humo — volutas lentas con luz lateral cálida. uP: x=tiempo y=semilla z=calidez w=intensidad
uniform vec4 uP;
out vec4 fragColor;
//@COMUN
void main(){
  vec2 uv=vUV.st; float asp=uTDOutputInfo.res.z/uTDOutputInfo.res.w;
  vec2 p=(uv-.5)*vec2(asp,1.)*2.2 + uP.y*4.7;
  float t=uP.x*0.05;
  p.y-=t*.7;
  vec2 w=vec2(fbm(p*1.4+vec2(0.,t)), fbm(p*1.4+vec2(3.1,-t)));
  float s=fbm(p*2.+2.6*w);
  s=smoothstep(.42,.86,s);
  float borde=s*(1.-s)*4.;
  float lado=smoothstep(.75,-.35,(uv.x-.5)*2.);
  vec3 calida=mix(vec3(.78,.76,.70), vec3(1.,.72,.45), uP.z);
  vec3 col=vec3(.028,.033,.034);
  col+=mix(vec3(.30,.38,.34), calida, lado)*pow(s,1.4)*.85*uP.w;
  col+=vec3(.18,.24,.21)*borde*.25;
  fragColor=TDOutputSwizzle(vec4(col,1.));
}
