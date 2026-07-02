// Auto-generated bodies index
import ch1 from './chapter-1-bodies.js'
import ch2 from './chapter-2-bodies.js'
import ch3 from './chapter-3-bodies.js'
import ch4 from './chapter-4-bodies.js'
import ch5 from './chapter-5-bodies.js'
import ch6 from './chapter-6-bodies.js'
import ch7 from './chapter-7-bodies.js'
import ch8 from './chapter-8-bodies.js'

const allBodies = {}
const chapters = [ch1, ch2, ch3, ch4, ch5, ch6, ch7, ch8]

chapters.forEach(ch => {
  ch.forEach(p => {
    allBodies[p.num] = p.body
  })
})

export function getBody(pageNum) {
  return allBodies[pageNum] || ''
}
