int ledPins[] = {2, 3, 4, 5, 6}; 
int numLeds = 5;

void setup() {
  Serial.begin(9600);
  
  for (int i = 0; i < numLeds; i++) {
    pinMode(ledPins[i], OUTPUT);
  }
}

void loop() {
  if (Serial.available() > 0) {
    int fingersUp = Serial.parseInt(); 
    
    while(Serial.available() > 0) { Serial.read(); }

    for (int i = 0; i < numLeds; i++) {
      if (i < fingersUp) {
        digitalWrite(ledPins[i], HIGH); 
      } else {
        digitalWrite(ledPins[i], LOW);  
      }
    }
  }
}

