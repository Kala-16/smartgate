DynamicJsonDocument doc(256);
doc["secret"] = SECRET;
doc["sensor"] = d;
doc["session_id"] = session_id;

// Send trigger to backend
String triggerResp = postJSON(String(BACKEND) + "/trigger", doc);
Serial.println(triggerResp);

// Poll decision from backend
bool decided = false;

for (int i = 0; i < 3 && !decided; i++) {
  delay(1000);   // wait before polling

  DynamicJsonDocument poll(128);
  poll["secret"] = SECRET;
  poll["session_id"] = session_id;

  String res = postJSON(String(BACKEND) + "/esp32/decision", poll);
  Serial.println(res);

  DynamicJsonDocument out(256);
  deserializeJson(out, res);

  const char* status = out["status"] | "unknown";
  const char* command = out["command"] | "";

  if (strcmp(status, "approved") == 0 || strcmp(command, "open") == 0) {
    Serial.println("Gate opening...");
    gateServo.write(90);   // open gate
    delay(5000);

    gateServo.write(0);    // close gate
    Serial.println("Gate closed.");
    decided = true;
  } else {
    Serial.println("Access denied. Gate stays closed.");
    decided = true;
  }
}

// Debounce delay
delay(3000);
