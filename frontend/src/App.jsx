"use client"

import { useState } from "react"
import Header from "./components/header"
import Footer from "./components/footer"
import Sidebar from "./components/sidebar"
import ChatArea from "./components/chat-area"
export default function Home() {
  const [response, setResponse] = useState(null)
  const [loading, setLoading] = useState(false)
  const [sources, setSources] = useState([])

  return (
    <div className="min-h-screen bg-background flex flex-col lg:flex-row">
      {/* Sidebar - Hidden on mobile, visible on lg+ */}
      <Sidebar />

      {/* Main content area */}
      <div className="flex-1 flex flex-col">
        <Header />

        <ChatArea
          response={response}
          setResponse={setResponse}
          loading={loading}
          setLoading={setLoading}
          sources={sources}
          setSources={setSources}
        />

        <Footer />
      </div>
    </div>
  )
}
