// OWASP Top 10:2025 A04 Cryptographic Failures
// fixed version, companion language.
// JavaScript (Node, argon2 package)

import argon2 from "argon2";

const stored = await argon2.hash(password, { type: argon2.argon2id });
const ok = await argon2.verify(stored, attempt);
if (ok && argon2.needsRehash(stored)) { /* rehash and save */ }
