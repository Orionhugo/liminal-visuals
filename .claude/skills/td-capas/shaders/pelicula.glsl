// CAPA PELÍCULA — halo cálido en altas luces, dos temperaturas, negros con color, grano por frame y viñeta.
// uF: x=frame y=grano z=halo w=viñeta
uniform vec4 uF;
out vec4 fragColor;
//@COMUN
void main(){
  vec2 uv=vUV.st;
  vec3 c=texture(sTD2DInputs[0],uv).rgb;
  vec3 h=vec3(0.);
  for(int i=0;i<16;i++){ float a=float(i)*0.3927; float r=0.006+0.014*float(i%4);
    vec3 s=texture(sTD2DInputs[0],uv+vec2(cos(a),sin(a))*r*vec2(1.,.5625)).rgb; h+=max(s-.5,0.); }
  h/=16.;
  c+=h*vec3(1.,.42,.18)*uF.z*2.2;
  float l=dot(c,vec3(.299,.587,.114));
  c=mix(c*vec3(.86,1.03,.99), c*vec3(1.07,.98,.86), smoothstep(.15,.65,l));
  c=c*.93+vec3(.024,.03,.027);
  float g=hash(uv*uTDOutputInfo.res.zw + fract(uF.x*.6180339)*311.7)-.5;
  c+=g*uF.y*(.55+.9*(1.-l));
  vec2 v=uv-.5; c*=1.-uF.w*dot(v,v)*1.8;
  fragColor=TDOutputSwizzle(vec4(c,1.));
}
