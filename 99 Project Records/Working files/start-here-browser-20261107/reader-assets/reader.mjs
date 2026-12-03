const base = document.body.dataset.base;
const source = document.body.dataset.pdf;
const $ = id => document.getElementById(id);
const container = $('viewerContainer');
const status = $('status');
const layout = () => { container.style.top = $('toolbar').offsetHeight + 'px'; };
new ResizeObserver(layout).observe($('toolbar'));
layout();

try {
  const pdfjs = await import(base + 'pdfjs/build/pdf.mjs');
  globalThis.pdfjsLib = pdfjs;
  pdfjs.GlobalWorkerOptions.workerSrc = base + 'pdfjs/build/pdf.worker.mjs';
  const {EventBus, PDFLinkService, PDFViewer, PDFFindController} = await import(base + 'pdfjs/web/pdf_viewer.mjs');
  const eventBus = new EventBus();
  const linkService = new PDFLinkService({eventBus});
  const findController = new PDFFindController({eventBus, linkService});
  const viewer = new PDFViewer({container, viewer: $('viewer'), eventBus, linkService, findController,
    imageResourcesPath: base + 'pdfjs/web/images/', annotationEditorMode: -1, enableScripting: false});
  linkService.setViewer(viewer);
  eventBus.on('pagesinit', () => {
    viewer.currentScaleValue = 'page-width';
    if (location.hash) linkService.setHash(location.hash.slice(1));
  });
  eventBus.on('pagerendered', () => { status.textContent = ''; });
  eventBus.on('pagechanging', ({pageNumber}) => {
    $('page').value = pageNumber;
    $('previous').disabled = pageNumber <= 1;
    $('next').disabled = pageNumber >= viewer.pagesCount;
  });
  const loading = pdfjs.getDocument({url: source, cMapUrl: base + 'pdfjs/cmaps/', cMapPacked: true,
    standardFontDataUrl: base + 'pdfjs/standard_fonts/', wasmUrl: base + 'pdfjs/wasm/'});
  const pdf = await loading.promise;
  viewer.setDocument(pdf);
  linkService.setDocument(pdf);
  $('total').textContent = 'of ' + pdf.numPages;
  $('page').max = pdf.numPages;
  ['page','next','smaller','zoom','larger'].forEach(id => { $(id).disabled = false; });
  $('previous').onclick = () => { viewer.currentPageNumber = Math.max(1, viewer.currentPageNumber - 1); };
  $('next').onclick = () => { viewer.currentPageNumber = Math.min(pdf.numPages, viewer.currentPageNumber + 1); };
  $('page').onchange = () => { viewer.currentPageNumber = Math.max(1, Math.min(pdf.numPages, Number($('page').value) || 1)); };
  $('zoom').onchange = () => { viewer.currentScaleValue = $('zoom').value; };
  $('smaller').onclick = () => { viewer.currentScale = Math.max(.25, viewer.currentScale / 1.2); };
  $('larger').onclick = () => { viewer.currentScale = Math.min(4, viewer.currentScale * 1.2); };
  const find = () => eventBus.dispatch('find', {source: window, type: 'again', query: $('search').value,
    phraseSearch: true, caseSensitive: false, entireWord: false, highlightAll: true, findPrevious: false, matchDiacritics: false});
  $('find').onclick = find;
  $('search').onkeydown = event => { if (event.key === 'Enter') find(); };
  eventBus.on('updatefindmatchescount', ({matchesCount}) => { status.textContent = matchesCount.total ? `${matchesCount.current} of ${matchesCount.total} matches` : 'No matches'; });
  window.addEventListener('hashchange', () => linkService.setHash(location.hash.slice(1)));
  window.addEventListener('resize', () => {
    if ($('zoom').value === 'page-width' || $('zoom').value === 'page-fit') viewer.currentScaleValue = $('zoom').value;
  });
} catch (error) {
  status.textContent = 'Could not open this PDF.';
  const message = document.createElement('p');
  message.className = 'error';
  message.textContent = 'The reader could not load this file. You can use Save PDF above. ' + error.message;
  container.replaceChildren(message);
  console.error(error);
}
