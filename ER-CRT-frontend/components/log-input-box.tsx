"use client"

import type React from "react"

import { useRef, useState } from "react"
import { Textarea } from "@/components/ui/textarea"
import { Button } from "@/components/ui/button"
import { Input } from "@/components/ui/input"

export function LogInputBox({ onAnalyze }: { onAnalyze: (text: string) => void }) {
  const [value, setValue] = useState("")
  const fileRef = useRef<HTMLInputElement>(null)

  const handleFile = async (file: File) => {
    const text = await file.text()
    setValue((prev) => (prev ? prev + "\n" + text : text))
  }

  const onFileChange = async (e: React.ChangeEvent<HTMLInputElement>) => {
    const f = e.target.files?.[0]
    if (f) await handleFile(f)
    if (fileRef.current) fileRef.current.value = ""
  }

  return (
    <div className="space-y-3">
      <Textarea
        placeholder="Paste your error log here..."
        value={value}
        onChange={(e) => setValue(e.target.value)}
        className="min-h-40"
      />
      <div className="flex items-center gap-2">
        <Input ref={fileRef} type="file" accept=".txt,.log,.md" onChange={onFileChange} className="max-w-xs" />
        <Button onClick={() => value.trim() && onAnalyze(value.trim())}>Analyze</Button>
      </div>
    </div>
  )
}
