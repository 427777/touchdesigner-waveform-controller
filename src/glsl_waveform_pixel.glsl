uniform float uProgress;
out vec4 fragColor;
void main() {
    float waveform = texture(sTD2DInputs[0], vUV.st).r;
    vec3 background = vec3(0.035, 0.045, 0.065);
    vec3 color = vUV.x <= uProgress ? vec3(0.52, 0.81, 0.82) : vec3(0.30, 0.34, 0.40);
    fragColor = TDOutputSwizzle(vec4(mix(background, color, waveform), 1.0));
}
