"use client"

import Link from "next/link"
import Image from "next/image"
import { useAuth } from "@/context/auth-context"
import { Button } from "@/components/ui/button"
import { ThemeToggle } from "@/components/theme-toggle"
import { cn } from "@/lib/utils"

export function Navbar({ className }: { className?: string }) {
  const { user } = useAuth()
  return (
    <header className={cn("w-full border-b bg-card", className)}>
      <div className="mx-auto flex max-w-6xl items-center justify-between px-4 py-3">
        <div className="flex items-center gap-3">
          <Image src="/placeholder-logo.jpg" alt="Logo" width={24} height={24} />
          <Link href="/dashboard" className="font-semibold">
            Error Log Doctor
          </Link>
          <nav className="ml-6 hidden items-center gap-4 text-sm md:flex">
            <Link href="/dashboard" className="hover:underline">
              Dashboard
            </Link>
            <Link href="/analyzer" className="hover:underline">
              Analyzer
            </Link>
            <Link href="/settings" className="hover:underline">
              Settings
            </Link>
          </nav>
        </div>
        <div className="flex items-center gap-2">
          <ThemeToggle />
          {user ? (
            <div aria-label="user" className="text-sm opacity-80">
              {user.email}
            </div>
          ) : (
            <Button asChild size="sm">
              <Link href="/login">Login</Link>
            </Button>
          )}
        </div>
      </div>
    </header>
  )
}
