// Six-pixel electronic retina, digital version (Arduino Uno).
// Each pixel reports its reading minus the average of its neighbors.
// Wiring per pixel: 5 V -> phototransistor collector; emitter -> A0..A5,
// and through 10 kOhm to ground.

const int N = 6;
int v[N];

void setup() { Serial.begin(9600); }

void loop() {
  for (int i = 0; i < N; i++) v[i] = analogRead(A0 + i);

  for (int i = 0; i < N; i++) {
    int avg;
    if (i == 0)          avg = v[1];
    else if (i == N - 1) avg = v[N - 2];
    else                 avg = (v[i - 1] + v[i + 1]) / 2;

    Serial.print(v[i] - avg);
    Serial.print(i < N - 1 ? '\t' : '\n');
  }
  delay(200);
}
