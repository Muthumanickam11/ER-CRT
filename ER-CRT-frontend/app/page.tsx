"use client"

import { useEffect } from "react"
import { useRouter } from "next/navigation"
import { Spinner } from "@/components/ui/spinner"

export default function Home() {
  const router = useRouter()
  useEffect(() => {
    const user = typeof window !== "undefined" ? localStorage.getItem("authUser") : null
    if (user) router.replace("/dashboard")
    else router.replace("/login")
  }, [router])

  return (
    <div className="flex min-h-[60vh] items-center justify-center">
      <Spinner />
      <span className="sr-only">Redirecting...</span>
    </div>
  )
}
