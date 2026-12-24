// The sign for each kind of unit, after the usual military map symbols, drawn in a 24 by 16 box.
export const SIGNS = {
  inf: 'M1 1L23 15M23 1L1 15', eng: 'M7 12V5H17V12M12 5V12', rec: 'M1 15L23 1', tank: 'M7 4.5H17A3.5 3.5 0 0 1 17 11.5H7A3.5 3.5 0 0 1 7 4.5Z', at: 'M1 15L12 2L23 15',
  art: 'M12 5A3 3 0 1 0 12 11A3 3 0 1 0 12 5M12 6V10M10 8H14', nav: 'M12 2V13M8 5H16M5 9Q7 14 12 14Q17 14 19 9', aa: 'M3 15Q3 3 12 3Q21 3 21 15', ftr: 'M12 2V14M3 9L12 6L21 9M9 14H15', atk: 'M12 1V11M4 6H20M12 15L9 11H15Z',
};
export const signSvg = (k) => `<svg viewBox="0 0 24 16" aria-hidden="true"><rect x=".75" y=".75" width="22.5" height="14.5" rx="1"/><path d="${SIGNS[k]}"/></svg>`;
