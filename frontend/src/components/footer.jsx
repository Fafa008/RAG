import { Shield, Zap, Target } from "lucide-react"

export default function Footer() {
  return (
    <footer className="border-t border-border bg-card backdrop-blur-sm py-6 mt-8">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="grid grid-cols-1 md:grid-cols-3 gap-6 mb-6">
          <div className="flex items-center gap-3 text-sm">
            <Shield className="w-5 h-5 text-primary flex-shrink-0" />
            <span className="text-muted-foreground">Données sécurisées et chiffrées</span>
          </div>
          <div className="flex items-center gap-3 text-sm">
            <Zap className="w-5 h-5 text-primary flex-shrink-0" />
            <span className="text-muted-foreground">Réponses en temps réel</span>
          </div>
          <div className="flex items-center gap-3 text-sm">
            <Target className="w-5 h-5 text-primary flex-shrink-0" />
            <span className="text-muted-foreground">Précision juridique certifiée</span>
          </div>
        </div>
        <div className="border-t border-border pt-6 flex flex-col sm:flex-row justify-between items-center gap-4">
          <p className="text-xs text-muted-foreground text-center sm:text-left">
            © 2025 RAG Droit Malagasy — Powered by ChromaDB & AI
          </p>
          <div className="flex items-center gap-4 text-xs text-muted-foreground">
            <a href="#" className="hover:text-foreground transition-colors">
              Mentions légales
            </a>
            <a href="#" className="hover:text-foreground transition-colors">
              Confidentialité
            </a>
            <a href="#" className="hover:text-foreground transition-colors">
              Contact
            </a>
          </div>
        </div>
      </div>
    </footer>
  )
}
