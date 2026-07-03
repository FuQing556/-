export default function TreatmentPlan({ plan, localPolicies }) {
  if (!plan) return null

  const sections = [
    { emoji: '🦠', title: '病原', content: plan.pathogen },
    { emoji: '🔍', title: '症状', content: plan.symptoms },
    { emoji: '📅', title: '发生规律', content: plan.occurrence },
    { emoji: '🌱', title: '农业防治', content: plan.agricultural_control },
    { emoji: '🐞', title: '生物防治', content: plan.biological_control },
    { emoji: '💊', title: '化学防治', content: plan.chemical_control },
  ].filter(s => s.content)

  return (
    <div className="space-y-3">
      {/* 防治方案 */}
      <div className="bg-white rounded-xl p-4 shadow-sm space-y-3">
        <h3 className="font-bold text-gray-800 flex items-center gap-2">
          📋 {plan.disease_name_cn || '病害'} — 综合防治方案
        </h3>

        {sections.map((s, i) => (
          <div key={i}>
            <h4 className="text-sm font-semibold text-gray-700 mb-1">
              {s.emoji} {s.title}
            </h4>
            <p className="text-sm text-gray-600 leading-relaxed">{s.content}</p>
          </div>
        ))}

        {/* 推荐农药 */}
        {plan.recommended_pesticides?.length > 0 && (
          <div>
            <h4 className="text-sm font-semibold text-gray-700 mb-1">🧪 推荐农药</h4>
            <div className="flex flex-wrap gap-1.5">
              {plan.recommended_pesticides.map((p, i) => (
                <span key={i} className="px-2 py-1 bg-yellow-50 border border-yellow-200 text-yellow-800 rounded-full text-xs">
                  {p}
                </span>
              ))}
            </div>
          </div>
        )}

        {/* 预防提示 */}
        {plan.prevention_tips && (
          <div>
            <h4 className="text-sm font-semibold text-gray-700 mb-1">🛡️ 预防提示</h4>
            <p className="text-sm text-gray-600 leading-relaxed">{plan.prevention_tips}</p>
          </div>
        )}
      </div>

      {/* 本地化政策 */}
      {localPolicies && (
        <div className="bg-blue-50 border border-blue-200 rounded-xl p-4 shadow-sm space-y-2">
          <h3 className="font-bold text-blue-800 flex items-center gap-2">
            📍 {localPolicies.region_name} — 本地政策
          </h3>
          <h4 className="text-sm font-semibold text-blue-700">{localPolicies.policy_title}</h4>
          <p className="text-sm text-blue-700/80 leading-relaxed">{localPolicies.policy_content}</p>

          {localPolicies.recommended_pesticides?.length > 0 && (
            <div>
              <h4 className="text-sm font-semibold text-blue-700 mb-1">🏪 本地推荐农药</h4>
              <div className="flex flex-wrap gap-1.5">
                {localPolicies.recommended_pesticides.map((p, i) => (
                  <span key={i} className="px-2 py-1 bg-white border border-blue-200 text-blue-700 rounded-full text-xs">
                    {p}
                  </span>
                ))}
              </div>
            </div>
          )}

          <p className="text-xs text-blue-500">数据来源：{localPolicies.source}</p>
        </div>
      )}
    </div>
  )
}
