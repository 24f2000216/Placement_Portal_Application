export function saveBlob(blob, filename) {
  const url = window.URL.createObjectURL(blob)
  const link = document.createElement('a')
  link.href = url
  link.setAttribute('download', filename)
  document.body.appendChild(link)
  link.click()
  link.remove()
  window.URL.revokeObjectURL(url)
}

export function isJsonBlob(blob) {
  return blob && blob.type && blob.type.includes('application/json')
}

export async function saveResponseBlob(response, filename) {
  const blob = response.data
  if (isJsonBlob(blob)) {
    const text = await blob.text()
    let message = 'The export could not be generated.'
    try {
      message = JSON.parse(text).message || message
    } catch {
      /* keep fallback message */
    }
    throw new Error(message)
  }
  saveBlob(blob, filename)
}
