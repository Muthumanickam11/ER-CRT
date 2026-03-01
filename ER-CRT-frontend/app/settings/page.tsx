"use client"

import { Navbar } from "@/components/navbar"
import { Sidebar } from "@/components/sidebar"
import { Protected } from "@/components/protected"
import { ThemeToggle } from "@/components/theme-toggle"
import { Button } from "@/components/ui/button"
import { useAuth } from "@/context/auth-context"
import { useRouter } from "next/navigation"
import { useToast } from "@/hooks/use-toast"

export default function SettingsPage() {
  const { logout } = useAuth()
  const router = useRouter()
  const { toast } = useToast()
  return (
    <Protected>
      <div className="min-h-screen">
        <Navbar />
        <div className="mx-auto grid max-w-6xl grid-cols-1 gap-4 px-4 py-6 md:grid-cols-[14rem_1fr]">
          <Sidebar />
          <main className="space-y-6">
            <section className="rounded-xl border bg-card p-6">
              <h1 className="text-xl font-semibold text-balance">Settings</h1>
              <div className="mt-4 flex flex-col gap-4">
                <div className="flex items-center justify-between rounded-lg border p-4">
                  <div>
                    <div className="text-sm font-medium">Theme</div>
                    <div className="text-sm opacity-80">Toggle light/dark mode</div>
                  </div>
                  <ThemeToggle />
                </div>

                <div className="flex items-center justify-between rounded-lg border p-4">
                  <div>
                    <div className="text-sm font-medium">Logout</div>
                    <div className="text-sm opacity-80">Sign out of your session</div>
                  </div>
                  <Button
                    variant="destructive"
                    onClick={() => {
                      logout()
                      toast({ description: "Logged out" })
                      router.replace("/login")
                    }}
                  >
                    Logout
                  </Button>
                </div>

                <div className="rounded-lg border p-4">
                  <div className="text-sm font-medium">Preferences (Coming Soon)</div>
                  <div className="text-sm opacity-80">Language, AI provider, and more.</div>
                </div>
              </div>
            </section>
          </main>
        </div>
      </div>
    </Protected>
  )
}
