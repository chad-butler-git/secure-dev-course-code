// OWASP Top 10:2025 A08 Software or Data Integrity Failures
// fixed version, companion language.
// Java. Read JSON into a fixed type, never `ObjectInputStream` on request data

// Not this:
// Object o = new ObjectInputStream(request.getInputStream()).readObject();
CartState state = objectMapper.readValue(json, CartState.class);
