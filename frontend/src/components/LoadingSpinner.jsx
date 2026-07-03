export default function LoadingSpinner({ size = 'md' }) {
  const sizeClass = size === 'sm' ? 'w-5 h-5' : 'w-10 h-10'
  return (
    <div className={`${sizeClass} border-3 border-gray-200 border-t-primary rounded-full animate-spin`}
         style={{ borderWidth: '3px' }} />
  )
}
