"use client"

import { useState } from "react"
import { FileText, Download } from "lucide-react"

export default function Sidebar() {
  const [sources, setSources] = useState([
    { id: 1, title: "Code Pénal 1835", type: "Loi", date: "2022" },
    { id: 2, title: "Code Civil Malagasy", type: "Code", date: "2021" },
    { id: 3, title: "Loi 2007-040", type: "Loi", date: "2020" },
    { id: 4, title: "Procédure Civile", type: "Code", date: "2021" },
    { id: 5, title: "Droit du Travail", type: "Code", date: "2020" },
  ])

  return (
    <aside className="hidden lg:flex flex-col w-80 border-r border-border bg-card backdrop-blur-sm h-screen sticky top-0">
      {/* Header */}
      <div className="p-6 border-b border-border">
        <h2 className="text-lg font-semibold text-foreground mb-1">Base Juridique</h2>
        <p className="text-sm text-muted-foreground">Documents de référence</p>
      </div>

      {/* Sources list */}
      <div className="flex-1 overflow-y-auto p-4 space-y-2">
        {sources.map((source) => (
          <div
            key={source.id}
            className="group p-4 rounded-lg hover:bg-muted border border-border transition-all cursor-pointer hover:border-primary/50 animate-slide-in"
          >
            <div className="flex items-start gap-3">
              <FileText className="w-4 h-4 text-primary mt-1 flex-shrink-0" />
              <div className="flex-1 min-w-0">
                <p className="text-sm font-medium text-foreground truncate">{source.title}</p>
                <p className="text-xs text-muted-foreground">
                  {source.type} • {source.date}
                </p>
              </div>
            </div>
          </div>
        ))}
      </div>

      {/* Footer */}
      <div className="p-4 border-t border-border space-y-3">
        <button className="w-full flex items-center justify-center gap-2 bg-primary text-primary-foreground py-2 px-4 rounded-lg hover:bg-primary/90 transition-colors font-medium text-sm">
          <Download className="w-4 h-4" />
          Exporter Base
        </button>
        <div className="text-xs text-muted-foreground text-center">
          <p>345 documents</p>
          <p>Dernière mise à jour: aujourd'hui</p>
        </div>
      </div>
    </aside>
  )
}
