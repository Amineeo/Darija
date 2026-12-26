import { describe, expect, it } from 'vitest';
import { comparerReponse, type Attendue } from '../src/domaine/comparer.ts';

const m = (latin: string, arabe: string): Attendue => ({ latin, arabe });
const oiseau = m('Tir', 'طير');
const corpus = [
  m('nta', 'نتا'), m('nti', 'نتي'), m('chnou', 'شنو'), m('chkoun', 'شكون'), m('9elb', 'قلب'), m('kelb', 'كلب'), m('7al', 'حال'), m('hal', 'هال'),
  m('Tin', 'طين'), m('tin', 'تين'), m('Sif', 'صيف'), m('sif', 'سيف'), m('men', 'من'), m('mnin', 'منين'), m('3am', 'عام'), m('7mam', 'حمام'), m('7emmam', 'حمّام'), oiseau,
];
const juger = (saisie: string, attendue: Attendue) => comparerReponse(saisie, [attendue], corpus);

describe('comparerReponse', () => {
  it.each<[string, Attendue]>([
    ['salam', m('salam', 'سلام')],
    ['  Salam, labas ? '.toLowerCase(), m('salam, labas?', 'سلام، لاباس؟')],
    ['سلام', m('salam', 'سلام')],
    ['سَلام', m('salam', 'سلام')],
    ['انا', m('ana', 'أنا')],
    ['حمّام', m('7emmam', 'حمّام')],
    ['salam labas', m('salam, labas?', 'سلام، لاباس؟')],
  ])('exact : %s', (s, a) => expect(juger(s, a).resultat).toBe('exact'));

  it.each<[string, Attendue]>([
    ['Salam', m('salam', 'سلام')],
    ['khobz', m('5oubz', 'خبز')],
    ['xoubz', m('5oubz', 'خبز')],
    ['4ali', m('ghali', 'غالي')],
    ['8ali', m('ghali', 'غالي')],
    ['8na', m('hna', 'هنا')],
    ['shnou', m('chnou', 'شنو')],
    ['chno', m('chnou', 'شنو')],
    ['chnu', m('chnou', 'شنو')],
    ['mezian', m('mezyan', 'مزيان')],
    ['mzyan', m('mezyan', 'مزيان')],
    ['talib', m('Talib', 'طالب')],
    ['sa7bi', m('Sa7bi', 'صاحبي')],
    ['kanhder', m('kanhDer', 'كنهضر')],
    ['tanhder', m('kanhDer', 'كنهضر')],
    ['tathder', m('kathDer', 'كتهضر')],
    ['makanhderch', m('ma kanhDerch', 'ما كنهضرش')],
    ['howa', m('houwa', 'هو')],
    ['hia', m('hiya', 'هي')],
    ['chouia', m('chwiya', 'شوية')],
    ['chokran', m('choukran', 'شكرا')],
    ['wakha', m('wa5a', 'واخا')],
    ['qahwa', m('9ahwa', 'قهوة')],
    ['soal', m('sou2al', 'سؤال')],
    ['ou nta', m('w nta', 'و نتا')],
    ['bghété', m('bghiti', 'بغيتي')],
    ['كانهضر', m('kanhDer', 'كنهضر')],
    ['شويه', m('chwiya', 'شوية')],
  ])('variante : %s', (s, a) => expect(juger(s, a).resultat).toBe('variante'));

  it.each<[string, Attendue, string]>([
    ['hout', m('7out', 'حوت'), 'h'],
    ['7na', m('hna', 'هنا'), 'h'],
    ['kahwa', m('9ahwa', 'قهوة'), 'k'],
    ['afak', m('3afak', 'عافاك'), '3'],
    ['skar', m('sekkar', 'سكّر'), 'double'],
    ['bezaf', m('bezzaf', 'بزّاف'), 'double'],
    ['هوت', m('7out', 'حوت'), 'h'],
    ['سالا', m('3sala', 'عسالا'), '3'],
  ])('presque : %s', (s, a, confusion) => expect(juger(s, a)).toMatchObject({ resultat: 'presque', confusion }));

  it.each<[string, Attendue, string | null]>([
    ['kelb', m('9elb', 'قلب'), 'kelb'],
    ['klb', m('9elb', 'قلب'), 'kelb'],
    ['hal', m('7al', 'حال'), 'hal'],
    ['tin', m('Tin', 'طين'), 'tin'],
    ['Sif', m('sif', 'سيف'), 'Sif'],
    ['nti', m('nta', 'نتا'), 'nti'],
    ['chkoun', m('chnou', 'شنو'), 'chkoun'],
    ['mnin', m('men', 'من'), 'mnin'],
    ['7mam', m('7emmam', 'حمّام'), '7mam'],
    ['كلب', m('9elb', 'قلب'), 'kelb'],
    ['salut', m('salam', 'سلام'), null],
    ['', m('salam', 'سلام'), null],
    [' ?! ', m('salam', 'سلام'), null],
    ['3', m('w', 'و'), null],
  ])('faux : « %s »', (s, a, autre) => {
    const r = juger(s, a);
    expect(r.resultat).toBe('faux');
    expect(r.autre?.latin ?? null).toBe(autre);
  });

  it('accepte n’importe laquelle des réponses attendues', () => {
    const r = comparerReponse('ana adam', [m('smiti adam', 'سميتي آدم'), m('ana adam', 'أنا آدم')], corpus);
    expect(r.resultat).toBe('exact');
  });
});
