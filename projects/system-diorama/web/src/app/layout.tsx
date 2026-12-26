import type { Metadata } from "next";
import "./globals.css";

export const metadata: Metadata = {
  title: "System Diorama Studio",
  description: "Unified 3D CAD viewer, live 2D plans, and electronics motion simulator",
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en" className="dark">
      <body className="min-h-screen antialiased selection:bg-amber-400/30 selection:text-amber-200">
        {children}
      </body>
    </html>
  );
}
