"use client"

import { Spinner } from "@/components/ui/spinner"

export function Loader() {
  return (
    <div className="flex items-center justify-center py-8">
      <Spinner />
    </div>
  )
}
