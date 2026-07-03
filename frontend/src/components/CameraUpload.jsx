import { useRef } from 'react'

export default function CameraUpload({ onFileSelect, preview }) {
  const galleryRef = useRef(null)
  const cameraRef = useRef(null)

  const handleFile = (e) => {
    const file = e.target.files?.[0]
    if (file) {
      onFileSelect(file)
    }
    // 重置 input，让同一个文件可以再次选择
    e.target.value = ''
  }

  return (
    <div>
      {preview ? (
        /* 已选图片预览 */
        <div className="relative rounded-xl overflow-hidden shadow-md">
          <img
            src={preview}
            alt="待诊断作物照片"
            className="w-full h-64 object-cover"
          />
          <button
            onClick={() => {
              onFileSelect(null)
            }}
            className="absolute top-2 right-2 bg-black/50 text-white w-8 h-8 rounded-full flex items-center justify-center text-sm"
          >
            ✕
          </button>
        </div>
      ) : (
        /* 上传选择区 */
        <div className="space-y-3">
          {/* 主按钮：从相册选择 */}
          <button
            onClick={() => galleryRef.current?.click()}
            className="w-full py-4 bg-primary text-white rounded-xl font-bold text-lg flex items-center justify-center gap-2 active:scale-[0.98] transition shadow-lg shadow-green-200"
          >
            <span className="text-2xl">🖼️</span>
            从相册选择照片
          </button>

          {/* 次按钮：拍照 */}
          <button
            onClick={() => cameraRef.current?.click()}
            className="w-full py-3 bg-white border-2 border-primary text-primary rounded-xl font-semibold flex items-center justify-center gap-2 active:scale-[0.98] transition"
          >
            <span className="text-xl">📷</span>
            拍照
          </button>

          {/* 提示 */}
          <p className="text-xs text-gray-400 text-center">
            支持 JPG、PNG、WEBP，最大 10MB
          </p>

          {/* 隐藏的文件输入 */}
          <input
            ref={galleryRef}
            type="file"
            accept="image/*"
            onChange={handleFile}
            className="hidden"
          />
          <input
            ref={cameraRef}
            type="file"
            accept="image/*"
            capture="environment"
            onChange={handleFile}
            className="hidden"
          />
        </div>
      )}
    </div>
  )
}
