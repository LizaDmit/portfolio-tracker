import type { Metadata } from "next";
import { Figtree } from "next/font/google";
import Navigation from "@/components/Navigation";
import Skyline from "@/components/Skyline";
import "./globals.css";

const figtree = Figtree({ variable: "--font-figtree", subsets: ["latin"] });

export const metadata: Metadata = {
  title: "Portfolio Tracker",
  description: "Multi-currency portfolio dashboard",
};

export default function RootLayout({ children }: LayoutProps<"/">) {
  return (
    <html lang="en" className={`${figtree.variable} h-full antialiased`}>
      <body className="relative isolate min-h-full">
        <Skyline />
        <Navigation />
        {children}
      </body>
    </html>
  );
}
