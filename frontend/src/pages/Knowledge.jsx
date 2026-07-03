import { useState, useEffect } from 'react'
import { getKnowledgeList, getKnowledgeDetail, getCrops } from '../services/api'
import TreatmentPlan from '../components/TreatmentPlan'

export default function Knowledge() {
  const [items, setItems] = useState([])
  const [crops, setCrops] = useState([])
  const [selectedCrop, setSelectedCrop] = useState('')
  const [search, setSearch] = useState('')
  const [loading, setLoading] = useState(false)
  const [detail, setDetail] = useState(null)

  useEffect(() => {
    getCrops().then(setCrops).catch(() => {})
    loadList()
  }, [])

  const loadList = async (crop = '', q = '') => {
    setLoading(true)
    try {
      const data = await getKnowledgeList(crop, q)
      setItems(data.items || [])
    } catch {
      setItems([])
    } finally {
      setLoading(false)
    }
  }

  const handleCropChange = (crop) => {
    setSelectedCrop(crop)
    loadList(crop, search)
  }

  const handleSearch = (e) => {
    e.preventDefault()
    loadList(selectedCrop, search)
  }

  const handleViewDetail = async (diseaseName) => {
    try {
      const data = await getKnowledgeDetail(diseaseName)
      setDetail(data)
    } catch {
      setDetail(null)
    }
  }

  return (
    <div className="space-y-4">
      <h2 className="text-lg font-bold text-gray-800">📚 病虫害知识库</h2>

      {/* 搜索 */}
      <form onSubmit={handleSearch} className="flex gap-2">
        <input
          type="text"
          value={search}
          onChange={e => setSearch(e.target.value)}
          placeholder="搜索病害名称..."
          className="flex-1 px-3 py-2 border border-gray-200 rounded-lg text-sm focus:outline-none focus:ring-2 focus:ring-primary/30"
        />
        <button type="submit" className="px-4 py-2 bg-primary text-white rounded-lg text-sm">
          搜索
        </button>
      </form>

      {/* 作物筛选 */}
      <div className="flex flex-wrap gap-2">
        <button
          onClick={() => handleCropChange('')}
          className={`px-3 py-1 rounded-full text-xs transition ${!selectedCrop ? 'bg-primary text-white' : 'bg-gray-100 text-gray-600'}`}
        >
          全部
        </button>
        {crops.map(crop => (
          <button
            key={crop}
            onClick={() => handleCropChange(crop)}
            className={`px-3 py-1 rounded-full text-xs transition ${selectedCrop === crop ? 'bg-primary text-white' : 'bg-gray-100 text-gray-600'}`}
          >
            {crop}
          </button>
        ))}
      </div>

      {/* 列表 */}
      {loading ? (
        <div className="text-center py-10 text-gray-400">加载中...</div>
      ) : items.length === 0 ? (
        <div className="text-center py-10 text-gray-400">暂无数据</div>
      ) : (
        <div className="space-y-2">
          {items.map((item, i) => (
            <div
              key={i}
              onClick={() => handleViewDetail(item.disease_name_en)}
              className="bg-white rounded-xl p-3 shadow-sm cursor-pointer hover:shadow-md transition active:scale-[0.98]"
            >
              <div className="flex justify-between items-start">
                <div>
                  <span className="text-xs bg-green-100 text-green-700 px-2 py-0.5 rounded-full">
                    {item.crop_name}
                  </span>
                  <h4 className="font-semibold text-gray-800 mt-1">{item.disease_name_cn}</h4>
                </div>
                <span className="text-xs text-gray-400">→</span>
              </div>
              <p className="text-xs text-gray-500 mt-1 line-clamp-2">{item.symptoms}</p>
            </div>
          ))}
        </div>
      )}

      {/* 详情弹窗 */}
      {detail && (
        <div className="fixed inset-0 bg-black/50 z-50 flex items-end sm:items-center justify-center"
             onClick={() => setDetail(null)}>
          <div className="bg-white rounded-t-2xl sm:rounded-2xl max-h-[85vh] overflow-y-auto w-full sm:max-w-lg p-4 space-y-3"
               onClick={e => e.stopPropagation()}>
            <div className="flex justify-between items-center">
              <h3 className="font-bold text-lg">{detail.disease_name_cn}</h3>
              <button onClick={() => setDetail(null)} className="text-gray-400 text-xl">✕</button>
            </div>
            <TreatmentPlan plan={detail} />
            <button
              onClick={() => setDetail(null)}
              className="w-full py-2 bg-gray-100 rounded-lg text-sm text-gray-600"
            >
              关闭
            </button>
          </div>
        </div>
      )}
    </div>
  )
}
