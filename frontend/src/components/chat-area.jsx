"use client"
import QuestionForm from "./QuestionForm"
import ResponseDisplay from "./ResponseDisplay"
import SourcesList from "./SourcesList"


export default function ChatArea({ response, setResponse, loading, setLoading, sources, setSources }) {
  return (
    <main className="flex-1 overflow-y-auto">
      <div className="max-w-4xl mx-auto w-full px-4 sm:px-6 lg:px-8 py-8">
        <div className="space-y-6">
          {/* Welcome message - shown when no response */}
          {!response && !loading && (
            <div className="text-center py-12 animate-fade-in">
              <h2 className="text-3xl sm:text-4xl font-bold text-foreground mb-2">Posez votre question juridique</h2>
              <p className="text-muted-foreground text-lg">
                Obtenez des réponses précises basées sur la législation malagache
              </p>
            </div>
          )}

          {/* Input form */}
          <div className="animate-fade-in">
            <QuestionForm onResponse={setResponse} loading={loading} setLoading={setLoading} />
          </div>

          {/* Loading state */}
          {loading && (
            <div className="bg-card rounded-xl p-8 shadow-sm border border-border text-center animate-fade-in">
              <div className="flex justify-center items-center gap-3 flex-col">
                <div className="w-8 h-8 rounded-full border-2 border-primary border-t-transparent animate-spin"></div>
                <p className="text-muted-foreground font-medium">Recherche dans la base juridique...</p>
                <p className="text-xs text-muted-foreground">Cela peut prendre quelques secondes</p>
              </div>
            </div>
          )}

          {/* Response and sources */}
          {response && !loading && (
            <div className="space-y-6 animate-fade-in">
              <ResponseDisplay response={response} />
              <SourcesList />
            </div>
          )}
        </div>
      </div>
    </main>
  )
}
