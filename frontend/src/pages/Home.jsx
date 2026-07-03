import { useState, useCallback } from 'react'
import { useNavigate } from 'react-router-dom'
import CameraUpload from '../components/CameraUpload'
import RegionSelector from '../components/RegionSelector'
import LoadingSpinner from '../components/LoadingSpinner'
import { diagnose } from '../services/api'

export default function Home() {
  const navigate = useNavigate()
  const [selectedFile, setSelectedFile] = useState(null)
  const [preview, setPreview] = useState(null)
  const [regionId, setRegionId] = useState('')
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState('')

  const handleFileSelect = useCallback((file) => {
    setSelectedFile(file)
    setPreview(URL.createObjectURL(file))
    setError('')
  }, [])

  const handleDiagnose = async () => {
    if (!selectedFile) {
      setError('请先拍摄或选择一张病虫害照片')
      return
    }
    setLoading(true)
    setError('')
    try {
      const result = await diagnose(selectedFile, regionId)
      // 通过 sessionStorage 传递结果（避免 URL 过长）
      sessionStorage.setItem('diagnosisResult', JSON.stringify(result))
      navigate('/result')
    } catch (err) {
      const msg = err.response?.data?.detail || err.message || '识别失败，请重试'
      setError(msg)
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="space-y-4">
      {/* 标题 */}
      <div className="text-center py-2">
        <h2 className="text-lg font-bold text-gray-800">📸 拍照识别病虫害</h2>
        <p className="text-sm text-gray-500 mt-1">
          拍摄作物叶片或果实，AI 即时诊断并给出防治建议
        </p>
      </div>

      {/* 地区选择 */}
      <RegionSelector value={regionId} onChange={setRegionId} />

      {/* 拍照/上传区域 */}
      <CameraUpload onFileSelect={handleFileSelect} preview={preview} />

      {/* 错误提示 */}
      {error && (
        <div className="bg-red-50 border border-red-200 text-red-700 px-4 py-3 rounded-lg text-sm">
          ⚠️ {error}
        </div>
      )}

      {/* 诊断按钮 */}
      <button
        onClick={handleDiagnose}
        disabled={loading || !selectedFile}
        className={`
          w-full py-3.5 rounded-xl font-bold text-white text-lg transition-all
          ${loading || !selectedFile
            ? 'bg-gray-300 cursor-not-allowed'
            : 'bg-primary hover:bg-primaryDark active:scale-[0.98] shadow-lg shadow-green-200'
          }
        `}
      >
        {loading ? (
          <span className="flex items-center justify-center gap-2">
            <LoadingSpinner size="sm" />
            AI 分析中...
          </span>
        ) : (
          '🔍 开始诊断'
        )}
      </button>

      {/* 使用提示 */}
      <div className="bg-white rounded-xl p-4 shadow-sm">
        <h3 className="font-semibold text-gray-700 mb-2">📋 使用提示</h3>
        <ul className="text-sm text-gray-500 space-y-1.5">
          <li>✅ 拍摄清晰、光线充足的叶片或果实照片</li>
          <li>✅ 尽量让病变部位占据画面主体</li>
          <li>✅ 选择所在地区可获取本地化防治方案</li>
          <li>⏱ 识别耗时约 1-2 秒</li>
        </ul>
      </div>
    </div>
  )
}
