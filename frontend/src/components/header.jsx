import { Search, Menu } from "lucide-react"

export default function Header() {
  return (
    <header className="border-b border-border bg-card backdrop-blur-sm sticky top-0 z-40">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="flex items-center justify-between h-16 gap-4">
          {/* Logo and title */}
          <div className="flex items-center gap-3">
            <div className="w-10 h-10 bg-gradient-to-br from-primary to-accent rounded-lg flex items-center justify-center shadow-lg">
              <span className="text-primary-foreground font-bold text-lg">⚖</span>
            </div>
            <div className="hidden sm:block">
              <h1 className="text-xl font-bold text-foreground">RAG Droit Malagasy</h1>
              <p className="text-xs text-muted-foreground">Intelligence juridique</p>
            </div>
          </div>

          {/* Center search bar - hidden on mobile */}
          <div className="hidden md:flex flex-1 max-w-md mx-8">
            <div className="relative w-full">
              <Search className="absolute left-3 top-1/2 -translate-y-1/2 w-4 h-4 text-muted-foreground" />
              <input
                type="text"
                placeholder="Rechercher dans la base juridique..."
                className="w-full pl-10 pr-4 py-2 bg-muted border border-border rounded-lg focus:outline-none focus:ring-2 focus:ring-primary text-sm"
              />
            </div>
          </div>

          {/* Right actions */}
          <div className="flex items-center gap-3">
            <div className="w-8 h-8 bg-green-500/20 border border-green-500/30 rounded-full flex items-center justify-center">
              <span className="w-2 h-2 bg-green-500 rounded-full animate-pulse-soft"></span>
            </div>
            <button className="lg:hidden p-2 hover:bg-muted rounded-lg transition-colors">
              <Menu className="w-5 h-5 text-foreground" />
            </button>
          </div>
        </div>
      </div>
    </header>
  )
}
