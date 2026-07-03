import { useState, useEffect } from 'react'
import { useNavigate } from 'react-router-dom'
import DiagnosisCard from '../components/DiagnosisCard'
import TreatmentPlan from '../components/TreatmentPlan'

export default function Result() {
  const navigate = useNavigate()
  const [result, setResult] = useState(null)

  useEffect(() => {
    const stored = sessionStorage.getItem('diagnosisResult')
    if (stored) {
      try {
        setResult(JSON.parse(stored))
      } catch {
        navigate('/')
      }
    } else {
      navigate('/')
    }
  }, [navigate])

  if (!result) {
    return (
      <div className="flex items-center justify-center py-20">
        <div className="text-center">
          <div className="text-4xl mb-4">🌾</div>
          <p className="text-gray-500">加载结果中...</p>
        </div>
      </div>
    )
  }

  const { top_prediction, top3_predictions, treatment_plan, local_policies, message } = result
  const isHealthy = top_prediction.disease_name.toLowerCase().includes('healthy')

  return (
    <div className="space-y-4">
      {/* 返回按钮 */}
      <button
        onClick={() => navigate('/')}
        className="text-primary hover:text-primaryDark text-sm flex items-center gap-1"
      >
        ← 返回重新诊断
      </button>

      {/* 诊断卡片 */}
      <DiagnosisCard
        prediction={top_prediction}
        top3={top3_predictions || []}
        isHealthy={isHealthy}
        message={message}
      />

      {/* 防治方案（非健康时显示） */}
      {!isHealthy && treatment_plan && (
        <TreatmentPlan plan={treatment_plan} localPolicies={local_policies} />
      )}

      {/* 健康植株建议 */}
      {isHealthy && (
        <div className="bg-white rounded-xl p-4 shadow-sm">
          <h3 className="font-bold text-green-700 mb-2">✅ 继续保持</h3>
          <ul className="text-sm text-gray-600 space-y-1.5">
            <li>🌱 定期巡查田间，关注病虫害预警</li>
            <li>💧 科学灌溉施肥，维持植株健康</li>
            <li>📸 发现异常及时拍照诊断</li>
          </ul>
        </div>
      )}
    </div>
  )
}
