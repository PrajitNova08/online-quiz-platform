import { scrypt, pbkdf2, timingSafeEqual } from "node:crypto";
import { promisify } from "node:util";

const scryptAsync = promisify(scrypt);
const pbkdf2Async = promisify(pbkdf2);

export default {
    async fetch(request) {
        if (request.method !== "POST") {
            return new Response("Method not allowed", { status: 405 });
        }

        try {
            const { stored_hash, password } = await request.json();

            if (typeof password !== "string" ||
                typeof stored_hash !== "string" ||
                password.length > 128) {
                return Response.json({ valid: false });
            }

            const [method, salt, expected] = stored_hash.split("$");
            let actual;

            if (method === "scrypt:32768:8:1") {
                actual = await scryptAsync(password, salt, 64, {
                    N: 32768,
                    r: 8,
                    p: 1,
                    maxmem: 67108864
                });
            } else {
                const match = /^pbkdf2:sha256:(\d+)$/.exec(method);

                if (!match) {
                    return Response.json({ valid: false });
                }

                const iterations = Number(match[1]);

                if (iterations < 1 || iterations > 2000000) {
                    return Response.json({ valid: false });
                }

                actual = await pbkdf2Async(
                    password, salt, iterations, 32, "sha256"
                );
            }

            const expectedBytes = Buffer.from(expected, "hex");

            return Response.json({
                valid: actual.length === expectedBytes.length &&
                       timingSafeEqual(actual, expectedBytes)
            });

        } catch {
            return Response.json({ valid: false });
        }
    }
};
