"use client"

import { useState, useEffect } from "react"
import { Book, Download, FileText } from "lucide-react"
import { getSources } from "../services/api"

const SourcesList = () => {
  const [sources, setSources] = useState([])
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    const fetchSources = async () => {
      try {
        const data = await getSources()
        setSources(data.sources || [])
      } catch (error) {
        console.error("Erreur chargement sources:", error)
      } finally {
        setLoading(false)
      }
    }

    fetchSources()
  }, [])

  if (loading) {
    return (
      <div className="space-y-3">
        <div className="h-6 bg-muted rounded-lg animate-pulse"></div>
        <div className="space-y-2">
          {[1, 2, 3].map((i) => (
            <div key={i} className="h-16 bg-muted rounded-lg animate-pulse"></div>
          ))}
        </div>
      </div>
    )
  }

  return (
    <div className="space-y-4">
      <div className="flex items-center justify-between">
        <div className="flex items-center gap-2">
          <Book className="w-5 h-5 text-accent" />
          <h2 className="font-semibold text-foreground">Documents</h2>
        </div>
        <span className="text-xs font-medium px-2.5 py-1 bg-accent text-accent-foreground rounded-full">
          {sources.length}
        </span>
      </div>

      <div className="space-y-2 max-h-96 overflow-y-auto">
        {sources.map((source, index) => (
          <div
            key={index}
            className="p-3 bg-card border border-border rounded-xl hover:border-primary/50 hover:bg-secondary/30 transition-all duration-200 cursor-pointer group"
          >
            <div className="flex items-start gap-2">
              <FileText className="w-4 h-4 text-muted-foreground group-hover:text-accent mt-0.5 flex-shrink-0" />
              <div className="min-w-0 flex-1">
                <div className="font-medium text-sm text-foreground truncate group-hover:text-primary transition-colors">
                  {source.titre}
                </div>
                <div className="text-xs text-muted-foreground mt-0.5 space-y-0.5">
                  <div>Type: {source.type}</div>
                  <div>ID: {source.doc_id}</div>
                </div>
              </div>
            </div>
          </div>
        ))}
      </div>

      <button className="w-full flex items-center justify-center gap-2 bg-primary text-primary-foreground py-2.5 px-4 rounded-xl hover:bg-primary/90 transition-all duration-200 font-medium text-sm mt-2">
        <Download className="w-4 h-4" />
        Exporter la base
      </button>
    </div>
  )
}

export default SourcesList
