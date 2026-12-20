"use client";

import { useState, useEffect } from "react";

export interface AuthUser {
  sub: string;
  name: string | null;
  email: string | null;
  role: string | null;
}

/**
 * Check if user is authenticated by looking for token in sessionStorage.
 */
export function useAuth() {
  const [user, setUser] = useState<AuthUser | null>(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const token = typeof window !== "undefined"
      ? sessionStorage.getItem("lumen-forge-token")
      : null;

    if (token) {
      // Decode JWT token to get user info (HS256/demo token or RS256 production token)
      try {
        const payload = JSON.parse(
          Buffer.from(token.split(".")[1], "base64").toString("utf-8")
        );
        setUser({
          sub: payload.sub || payload.email || "unknown",
          name: payload.name || null,
          email: payload.email || null,
          role: payload.role || null,
        });
      } catch (e) {
        console.error("Failed to decode auth token:", e);
        setUser(null);
      }
    }

    setLoading(false);
  }, []);

  const login = (token: string) => {
    sessionStorage.setItem("lumen-forge-token", token);
    // Try to decode immediately
    try {
      const payload = JSON.parse(
        Buffer.from(token.split(".")[1], "base64").toString("utf-8")
      );
      setUser({
        sub: payload.sub || payload.email || "unknown",
        name: payload.name || null,
        email: payload.email || null,
        role: payload.role || null,
      });
    } catch (e) {
      console.error("Failed to decode auth token on login:", e);
    }
  };

  const logout = () => {
    sessionStorage.removeItem("lumen-forge-token");
    setUser(null);
  };

  return { user, loading, login, logout };
}
