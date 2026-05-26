import { Clock, Cpu, CheckCircle2 } from "lucide-react"

const ResponseDisplay = ({ response }) => {
  return (
    <div className="w-full space-y-6 animate-fade-in">
      <div className="flex items-center justify-between flex-wrap gap-4 p-4 bg-secondary/30 rounded-xl border border-border">
        <div className="flex items-center gap-6">
          <div className="flex items-center gap-2 text-sm">
            <Cpu className="w-4 h-4 text-accent" />
            <span className="text-muted-foreground">Modèle:</span>
            <span className="font-semibold text-foreground">{response.model_used}</span>
          </div>
          <div className="flex items-center gap-2 text-sm">
            <Clock className="w-4 h-4 text-accent" />
            <span className="text-muted-foreground">Temps:</span>
            <span className="font-semibold text-foreground">{response.processing_time}s</span>
          </div>
          <div className="flex items-center gap-2 text-sm">
            <CheckCircle2 className="w-4 h-4 text-green-600" />
            <span className="text-green-600 font-semibold">Réponse générée</span>
          </div>
        </div>
      </div>

      <div className="bg-muted/40 rounded-2xl p-6 border border-border">
        <div className="space-y-4 text-foreground leading-relaxed">
          {response.answer.split("\n").map(
            (paragraph, index) =>
              paragraph.trim() && (
                <p key={index} className="text-base">
                  {paragraph}
                </p>
              ),
          )}
        </div>
      </div>

      {response.sources && response.sources.length > 0 && (
        <div className="space-y-3">
          <h3 className="font-semibold text-foreground flex items-center gap-2">📚 Sources utilisées</h3>
          <div className="grid gap-3">
            {response.sources.map((source, index) => (
              <div
                key={index}
                className="p-4 bg-card border border-border rounded-xl hover:border-primary/50 transition-all duration-200 hover:shadow-md"
              >
                <div className="flex items-start gap-3">
                  <div className="w-6 h-6 bg-primary text-primary-foreground rounded-full flex items-center justify-center text-xs font-semibold flex-shrink-0">
                    {index + 1}
                  </div>
                  <div className="flex-1 min-w-0">
                    <div className="font-semibold text-foreground truncate">{source.titre}</div>
                    <div className="text-xs text-muted-foreground mt-1 space-y-1">
                      <div>
                        <span className="inline-block px-2 py-1 bg-secondary/50 rounded mr-2">{source.type}</span>
                        <span className="text-muted-foreground">ID: {source.doc_id}</span>
                      </div>
                      {source.date && <div className="text-muted-foreground">Date: {source.date}</div>}
                    </div>
                  </div>
                </div>
              </div>
            ))}
          </div>
        </div>
      )}
    </div>
  )
}

export default ResponseDisplay
