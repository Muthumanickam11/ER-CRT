"use client"

import Link from "next/link"
import { usePathname } from "next/navigation"
import { cn } from "@/lib/utils"

const items = [
  { href: "/dashboard", label: "Dashboard" },
  { href: "/analyzer", label: "Analyzer" },
  { href: "/settings", label: "Settings" },
]

export function Sidebar() {
  const pathname = usePathname()
  return (
    <aside className="hidden w-56 shrink-0 border-r bg-card md:block">
      <nav className="p-3">
        <ul className="space-y-1">
          {items.map((it) => (
            <li key={it.href}>
              <Link
                href={it.href}
                className={cn(
                  "block rounded-md px-3 py-2 text-sm hover:bg-accent",
                  pathname === it.href && "bg-accent",
                )}
              >
                {it.label}
              </Link>
            </li>
          ))}
        </ul>
      </nav>
    </aside>
  )
}
