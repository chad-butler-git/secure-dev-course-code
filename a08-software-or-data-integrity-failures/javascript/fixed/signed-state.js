// OWASP Top 10:2025 A08 Software or Data Integrity Failures
// fixed version, companion language.
// JavaScript (Node). Verify before parsing

const [body, mac] = token.split(".");
const good = crypto.createHmac("sha256", key).update(body).digest("hex");
if (!crypto.timingSafeEqual(Buffer.from(mac), Buffer.from(good))) {
  throw new Error("tampered");
}
const state = JSON.parse(Buffer.from(body, "base64url").toString());
