// LOOK 1 · Luz en el agua — cáusticas de cerca, lentas. uP: x=tiempo(s) y=semilla z=calidez(0-1) w=intensidad
uniform vec4 uP;
out vec4 fragColor;
//@COMUN
void main(){
  vec2 uv=vUV.st; float asp=uTDOutputInfo.res.z/uTDOutputInfo.res.w;
  vec2 p=(uv-.5)*vec2(asp,1.)*2.6 + uP.y*7.31;
  float t=uP.x*0.06;
  vec2 q=vec2(fbm(p+t), fbm(p+vec2(5.2,1.3)-t));
  vec2 r=vec2(fbm(p+3.5*q+vec2(1.7,9.2)+t*1.3), fbm(p+3.5*q+vec2(8.3,2.8)-t));
  float f=fbm(p+2.8*r);
  float ridge=pow(1.-abs(sin(f*10.+t*2.)), 7.);
  float zona=smoothstep(.25,.85, fbm(p*.45-t*.5));
  vec3 hondo=vec3(.035,.06,.058), medio=vec3(.10,.19,.16);
  vec3 calida=mix(vec3(.55,.62,.48), vec3(.95,.66,.32), uP.z);
  vec3 col=mix(hondo, medio, smoothstep(.3,.8,f));
  col+=calida*ridge*(.25+.75*zona)*uP.w;
  fragColor=TDOutputSwizzle(vec4(col,1.));
}
