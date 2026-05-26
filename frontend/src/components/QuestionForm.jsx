"use client"

import { useState } from "react"
import { Send, Loader2, Zap } from "lucide-react"
import { askQuestion } from "../services/api"

const QuestionForm = ({ onResponse, loading, setLoading }) => {
  const [question, setQuestion] = useState("")

  const handleSubmit = async (e) => {
    e.preventDefault()
    if (!question.trim()) return

    setLoading(true)
    try {
      const response = await askQuestion(question)
      onResponse(response)
      setQuestion("")
    } catch (error) {
      console.error("Erreur:", error)
      alert("Erreur lors de la requête")
    } finally {
      setLoading(false)
    }
  }

  const quickSuggestions = [
    "Quelles sont les dispositions sur le mariage?",
    "Expliquez la procédure judiciaire",
    "Quels sont les droits des travailleurs?",
  ]

  const handleSuggestion = (suggestion) => {
    setQuestion(suggestion)
  }

  return (
    <div className="w-full space-y-4">
      <form onSubmit={handleSubmit} className="space-y-4">
        <div className="relative">
          <textarea
            value={question}
            onChange={(e) => setQuestion(e.target.value)}
            placeholder="Posez votre question juridique..."
            className="w-full h-28 p-4 bg-background border border-border rounded-2xl focus:ring-2 focus:ring-primary focus:border-transparent resize-none font-medium text-foreground placeholder-muted-foreground transition-all duration-200"
            disabled={loading}
          />
          <button
            type="submit"
            disabled={loading || !question.trim()}
            className="absolute bottom-3 right-3 bg-primary text-primary-foreground p-2.5 rounded-xl hover:bg-primary/90 disabled:opacity-50 disabled:cursor-not-allowed transition-all duration-200 flex items-center justify-center"
          >
            {loading ? <Loader2 className="w-5 h-5 animate-spin" /> : <Send className="w-5 h-5" />}
          </button>
        </div>

        {!question && (
          <div className="space-y-2">
            <p className="text-sm text-muted-foreground font-medium">Suggestions:</p>
            <div className="grid grid-cols-1 md:grid-cols-3 gap-2">
              {quickSuggestions.map((suggestion, index) => (
                <button
                  key={index}
                  type="button"
                  onClick={() => handleSuggestion(suggestion)}
                  disabled={loading}
                  className="p-3 bg-secondary/50 hover:bg-secondary text-foreground rounded-xl text-sm text-left transition-all duration-200 border border-border hover:border-primary/50 disabled:opacity-50"
                >
                  <Zap className="w-4 h-4 inline mr-2 text-accent" />
                  {suggestion}
                </button>
              ))}
            </div>
          </div>
        )}
      </form>
    </div>
  )
}

export default QuestionForm
