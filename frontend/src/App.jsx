import { Routes, Route } from 'react-router-dom'
import Home from './pages/Home'
import Result from './pages/Result'
import Knowledge from './pages/Knowledge'

export default function App() {
  return (
    <div className="min-h-screen bg-bg">
      {/* 顶部导航 */}
      <header className="bg-primary text-white sticky top-0 z-50 shadow-md">
        <div className="max-w-lg mx-auto px-4 py-3 flex items-center justify-between">
          <a href="/" className="flex items-center gap-2 no-underline text-white">
            <span className="text-2xl">🌾</span>
            <span className="font-bold text-lg">AI作物问诊</span>
          </a>
          <nav className="flex gap-3 text-sm">
            <a href="/" className="text-white/90 hover:text-white no-underline">诊断</a>
            <a href="/knowledge" className="text-white/90 hover:text-white no-underline">知识库</a>
          </nav>
        </div>
      </header>

      {/* 主内容 */}
      <main className="max-w-lg mx-auto px-4 py-4">
        <Routes>
          <Route path="/" element={<Home />} />
          <Route path="/result" element={<Result />} />
          <Route path="/knowledge" element={<Knowledge />} />
        </Routes>
      </main>

      {/* 底部安全区 */}
      <div className="safe-bottom" />
    </div>
  )
}
