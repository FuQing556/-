import { useState, useEffect } from 'react'
import { getRegions } from '../services/api'

export default function RegionSelector({ value, onChange }) {
  const [regions, setRegions] = useState([])
  const [open, setOpen] = useState(false)
  const [selectedName, setSelectedName] = useState('')

  useEffect(() => {
    getRegions()
      .then(setRegions)
      .catch(() => setRegions([]))
  }, [])

  // 从 value 推断显示名称
  useEffect(() => {
    if (!value) {
      setSelectedName('')
      return
    }
    for (const p of regions) {
      if (p.id === value) {
        setSelectedName(p.name)
        return
      }
      for (const c of p.children || []) {
        if (c.id === value) {
          setSelectedName(`${p.name} · ${c.name}`)
          return
        }
      }
    }
  }, [value, regions])

  return (
    <div className="relative">
      <button
        onClick={() => setOpen(!open)}
        className="w-full bg-white border border-gray-200 rounded-xl px-4 py-3 flex items-center justify-between text-left shadow-sm"
      >
        <div>
          <span className="text-sm text-gray-400">📍 选择所在地区</span>
          {selectedName && (
            <span className="ml-2 font-semibold text-gray-700">{selectedName}</span>
          )}
        </div>
        <span className="text-gray-300">{open ? '▲' : '▼'}</span>
      </button>

      {open && (
        <div className="absolute top-full left-0 right-0 mt-1 bg-white border border-gray-200 rounded-xl shadow-lg z-40 max-h-64 overflow-y-auto">
          {/* 不限地区 */}
          <button
            onClick={() => { onChange(''); setOpen(false) }}
            className={`w-full text-left px-4 py-2.5 text-sm hover:bg-gray-50 ${!value ? 'bg-green-50 text-primary font-bold' : 'text-gray-600'}`}
          >
            不限地区（通用方案）
          </button>

          {regions.map(province => (
            <div key={province.id}>
              {/* 省级 */}
              <button
                onClick={() => { onChange(province.id); setOpen(false) }}
                className={`w-full text-left px-4 py-2.5 text-sm font-semibold hover:bg-gray-50 border-t ${value === province.id ? 'bg-green-50 text-primary' : 'text-gray-700'}`}
              >
                {province.name}
              </button>
              {/* 市级 */}
              {(province.children || []).map(city => (
                <button
                  key={city.id}
                  onClick={() => { onChange(city.id); setOpen(false) }}
                  className={`w-full text-left pl-8 pr-4 py-2 text-sm hover:bg-gray-50 ${value === city.id ? 'bg-green-50 text-primary font-bold' : 'text-gray-500'}`}
                >
                  {city.name}
                </button>
              ))}
            </div>
          ))}
        </div>
      )}

      {/* 点击外部关闭 */}
      {open && (
        <div className="fixed inset-0 z-30" onClick={() => setOpen(false)} />
      )}
    </div>
  )
}
