"use client";

import Link from "next/link";
import { usePathname } from "next/navigation";

const pages = [
  { href: "/", name: "Dashboard" },
  { href: "/data-health", name: "Data health" },
  { href: "/add", name: "Add transaction" },
];

export default function Navigation() {
  const pathname = usePathname();
  return (
    <header className="mx-auto flex max-w-6xl flex-wrap items-center gap-x-10 gap-y-3 px-5 py-6 sm:px-8">
      <Link href="/" className="flex items-center gap-3 text-lg font-semibold">
        <svg viewBox="0 0 32 28" className="h-7" aria-hidden="true" fill="none" stroke="#a5f0ec" strokeWidth="2.6" strokeLinejoin="round" strokeLinecap="round">
          <path d="M3 26 V16 H10 V26 M10 26 V9 L17 3 V26 M17 13 H24 V26 M24 18 H29 V26" />
        </svg>
        Portfolio Tracker
      </Link>
      <nav className="flex gap-6 text-sm sm:ml-auto sm:gap-8">
        {pages.map((page) => (
          <Link
            key={page.href}
            href={page.href}
            className={`border-b-2 pb-1 hover:text-mint ${pathname === page.href ? "border-mint" : "border-transparent"}`}
          >
            {page.name}
          </Link>
        ))}
      </nav>
    </header>
  );
}
