export default function DiagnosisCard({ prediction, top3, isHealthy, message }) {
  const confidencePercent = Math.round(prediction.confidence * 100)
  const barColor = isHealthy
    ? 'bg-green-500'
    : confidencePercent >= 80
      ? 'bg-red-500'
      : confidencePercent >= 60
        ? 'bg-yellow-500'
        : 'bg-gray-400'

  return (
    <div className="bg-white rounded-xl p-4 shadow-sm space-y-3">
      {/* 主结果 */}
      <div className="text-center">
        <div className={`inline-flex items-center gap-2 px-3 py-1 rounded-full text-sm font-bold mb-2 ${
          isHealthy ? 'bg-green-100 text-green-700' : 'bg-red-100 text-red-700'
        }`}>
          {isHealthy ? '✅' : '⚠️'} {isHealthy ? '植株健康' : '检出病害'}
        </div>

        <h2 className="text-xl font-bold text-gray-800">
          {prediction.disease_name_cn}
        </h2>
        <p className="text-xs text-gray-400 mt-0.5">
          {prediction.crop_name} · {prediction.disease_name}
        </p>
      </div>

      {/* 置信度条 */}
      <div>
        <div className="flex justify-between text-sm mb-1">
          <span className="text-gray-500">置信度</span>
          <span className="font-bold">{confidencePercent}%</span>
        </div>
        <div className="h-2.5 bg-gray-100 rounded-full overflow-hidden">
          <div
            className={`h-full ${barColor} rounded-full transition-all duration-700`}
            style={{ width: `${confidencePercent}%` }}
          />
        </div>
      </div>

      {/* Top-3 预测 */}
      {top3.length > 0 && (
        <div className="border-t pt-3">
          <p className="text-xs text-gray-400 mb-2">其他可能的诊断：</p>
          <div className="space-y-1.5">
            {top3.map((p, i) => (
              <div key={i} className="flex justify-between items-center text-sm">
                <span className="text-gray-600">
                  {p.disease_name_cn}
                  <span className="text-gray-400 text-xs ml-1">({p.crop_name})</span>
                </span>
                <span className="text-gray-400 text-xs">{Math.round(p.confidence * 100)}%</span>
              </div>
            ))}
          </div>
        </div>
      )}

      {/* 消息 */}
      {message && (
        <p className="text-sm text-gray-500 text-center bg-gray-50 rounded-lg p-2">
          💡 {message}
        </p>
      )}
    </div>
  )
}
