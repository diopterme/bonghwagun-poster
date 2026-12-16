// 포스터를 열면 글·군 마크가 잘리거나 그림에 가려졌는지 사용자 화면에서 검사해, 문제가 있으면 빨간 띠를 띄운다(인쇄에는 안 나옴).
// AI가 화면을 볼 수 없는 환경에서도 사용자 컴퓨터의 실제 글씨체로 검사하려고 embed.py가 결과 파일에 넣는다.
addEventListener('load', () => document.fonts.ready.then(() => {
  const SLACK = 2; // px. 반올림 차이는 문제로 보지 않는다
  const x0 = scrollX, y0 = scrollY;

  // 검사할 것: 글(줄마다)과 맨 아래 띠의 그림(군 마크)
  function targets(poster) {
    const out = [];
    const walk = document.createTreeWalker(poster, NodeFilter.SHOW_TEXT);
    for (let t; (t = walk.nextNode());) {
      if (t.textContent.trim() && !t.parentElement.closest('svg, script, style')) out.push(t);
    }
    return out.concat([...poster.querySelectorAll('footer img')]);
  }

  function rects(node) {
    if (node.nodeType !== 3) return [node.getBoundingClientRect()];
    const range = document.createRange();
    range.selectNodeContents(node);
    return [...range.getClientRects()].filter(r => r.width && r.height);
  }

  function isCut(el, r) {
    for (let a = el.parentElement; a && a !== document.body; a = a.parentElement) {
      if (getComputedStyle(a).overflow === 'visible') continue;
      const b = a.getBoundingClientRect();
      if (r.bottom > b.bottom + SLACK || r.right > b.right + SLACK || r.top < b.top - SLACK || r.left < b.left - SLACK) return true;
    }
    return false;
  }

  // 그림은 네모 전체가 아니라 실제로 칠해진 점만 가린 것으로 본다(캐릭터 둘레의 투명한 여백은 통과)
  function opaqueAt(img, x, y) {
    const r = img.getBoundingClientRect();
    const c = document.createElement('canvas');
    c.width = Math.ceil(r.width); c.height = Math.ceil(r.height);
    const g = c.getContext('2d');
    try {
      g.drawImage(img, 0, 0, c.width, c.height);
      return g.getImageData(x - r.left, y - r.top, 1, 1).data[3] > 0;
    } catch (e) { return true; } // 읽을 수 없는 그림은 가린 것으로 본다
  }

  function paints(h, x, y) {
    if (h.tagName === 'IMG') return opaqueAt(h, x, y);
    if (h instanceof SVGElement) return h.tagName.toLowerCase() !== 'svg'; // 도형은 칠해진 곳에서만 잡힌다
    const s = getComputedStyle(h);
    return s.backgroundImage !== 'none' || s.backgroundColor !== 'rgba(0, 0, 0, 0)';
  }

  function coveredAt(el, x, y) {
    for (const h of document.elementsFromPoint(x, y)) {
      if (h === el || el.contains(h) || h.contains(el)) return false;
      if (paints(h, x, y)) return true;
    }
    return false;
  }

  // 한 줄을 따라 여러 점을 본다. 가운데만 보면 두 캐릭터 사이 빈틈에 걸려 놓친다
  const POINTS = 9;
  function isCovered(el, r) {
    const y = r.top + r.height / 2;
    for (let i = 0; i < POINTS; i++) {
      if (coveredAt(el, r.left + r.width * (i + 0.5) / POINTS, y)) return true;
    }
    return false;
  }

  for (const poster of document.querySelectorAll('.poster')) {
    const bad = new Set();
    for (const node of targets(poster)) {
      const el = node.nodeType === 3 ? node.parentElement : node;
      const name = (node.textContent || node.alt || '그림').trim().slice(0, 20);
      // 화면 밖 좌표는 elementFromPoint로 볼 수 없어 그 자리로 옮겨 본다. 다 끝나고 되돌리므로 화면은 움직이지 않는다
      const box = rects(node)[0];
      if (!box) continue;
      scrollTo(scrollX + box.left - innerWidth / 3, scrollY + box.top - innerHeight / 3);
      for (const r of rects(node)) {
        if (isCut(el, r)) bad.add('잘림: ' + name);
        else if (isCovered(el, r)) bad.add('가려짐: ' + name);
      }
    }
    if (bad.size) {
      const msg = document.createElement('p');
      msg.className = 'poster-check-warn';
      msg.style.cssText = 'max-width:210mm;margin:10mm auto 0;padding:4mm;background:#d32f2f;color:#fff;font:600 15px/1.5 sans-serif';
      msg.textContent = '⚠ 글이나 군 마크가 종이 밖으로 넘쳤거나 그림에 가려졌습니다. 이대로 인쇄하지 말고 이 문장을 Claude에게 그대로 알려 주세요. — ' + [...bad].slice(0, 5).join(' / ');
      poster.before(msg);
    }
  }
  scrollTo(x0, y0);
  const style = document.createElement('style');
  style.textContent = '@media print { .poster-check-warn { display: none } }';
  document.head.append(style);
}));
