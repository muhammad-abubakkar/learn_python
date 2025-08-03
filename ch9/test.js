const value = '11112222222222222222222333311115555'

function compress(value) {
  const meta = value.split('').reduce((meta, char, idx, list) => {
    const isSameChar = idx > 0 ? list[idx-1] === char : false
    
    if (isSameChar) {
      meta.chars[meta.index].count++
    } else {
      meta.index++
      meta.chars[meta.index] = {char, count: 1}
    }

    return meta
  }, {chars: {}, index: -1})

  let str = ''

  for (let x = 0; x <= meta.index; x++) {
    const char = meta.chars[x];
    const isCharNumber = !isNaN(char.char)
    const charValue = isCharNumber ? `_${char.char}` : char.char
    str += `${charValue}${char.count}`
  }
  return str
}

function decompress(value) {
  return value.match(/_?[\w\d]\d+/g).map(val => {
    const current = val.replace('_', '')
    const char = current[0]
    const count = +current.slice(1)
    return char.repeat(count)
  }).join('')
}
console.log(value)
console.log(compressed = compress(value))
console.log(decompress(compressed))