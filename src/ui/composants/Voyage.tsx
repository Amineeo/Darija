import type { Etape } from '../../domaine/boutique.ts';
import { ETOILE_MOTIF } from '../../domaine/zellige.ts';
import { Icone, type NomIcone } from './Icone.tsx';

/** Créneaux d'une muraille, de `x` à `fin`, posés à la hauteur `y`. */
const creneaux = (x: number, fin: number, y: number) => {
  let d = `M${x} 120V${y}`;
  for (let i = x; i < fin; i += 12) d += `V${y - 7}H${Math.min(fin, i + 6)}V${y}H${Math.min(fin, i + 12)}`;
  return `${d}V120Z`;
};
const tour = (x: number, y: number, l: number) => `M${x} 120V${y}H${x + l}V120Z`;
const minaret = (x: number, y: number) => `${tour(x, y, 22)}M${x + 5} ${y}V${y - 14}H${x + 17}V${y}ZM${x + 11} ${y - 30}L${x + 16} ${y - 14}H${x + 6}Z`;
const arche = (x: number, y: number) => `M${x} 120V${y}A9 9 0 0 1 ${x + 18} ${y}V120Z`;
const palmier = (x: number, y: number) => `M${x - 2} 120L${x - 1} ${y}H${x + 2}L${x + 3} 120ZM${x} ${y}Q${x - 16} ${y - 14} ${x - 26} ${y + 4}Q${x - 12} ${y - 4} ${x} ${y}Q${x + 16} ${y - 14} ${x + 26} ${y + 4}Q${x + 12} ${y - 4} ${x} ${y}Q${x - 8} ${y - 20} ${x - 20} ${y - 16}Q${x - 8} ${y - 10} ${x} ${y}Q${x + 8} ${y - 20} ${x + 20} ${y - 16}Q${x + 8} ${y - 10} ${x} ${y}Z`;
const voile = (x: number, y: number) => `M${x} ${y}V${y - 30}L${x + 20} ${y}ZM${x - 10} ${y + 3}H${x + 24}L${x + 16} ${y + 11}H${x - 4}Z`;
const MER = 'M0 88Q30 82 60 88T120 88T180 88T240 88T300 88T360 88V120H0Z';
const vague = (y: number) => `M0 ${y}Q15 ${y - 6} 30 ${y}T60 ${y}T90 ${y}T120 ${y}T150 ${y}T180 ${y}T210 ${y}T240 ${y}T270 ${y}T300 ${y}T330 ${y}T360 ${y}V${y + 4}Q345 ${y - 2} 330 ${y + 4}T300 ${y + 4}T270 ${y + 4}T240 ${y + 4}T210 ${y + 4}T180 ${y + 4}T150 ${y + 4}T120 ${y + 4}T90 ${y + 4}T60 ${y + 4}T30 ${y + 4}T0 ${y + 4}Z`;

type Couleur = 'vert' | 'bleu' | 'soleil' | 'craie' | 'trait';
interface Scene {
  soleil: readonly [number, number];
  /** Du fond vers l'avant. */
  plans: readonly (readonly [Couleur, string])[];
  icone: NomIcone;
}
const REMPLIR: Record<Couleur, string> = { vert: 'fill-vert', bleu: 'fill-bleu', soleil: 'fill-soleil', craie: 'fill-craie', trait: 'fill-trait' };

/** Une ambiance par étape : relief, ville et bord de mer, dessinés avec les seules couleurs du décor. */
const SCENES: Record<Etape, Scene> = {
  Tanger: { soleil: [70, 38], icone: 'phare', plans: [['trait', 'M190 92L250 56L300 76L360 48V120H190Z'], ['bleu', MER], ['craie', vague(98)], ['vert', 'M230 120Q290 76 360 84V120Z'], ['craie', 'M288 88L292 34H308L312 88Z'], ['soleil', 'M290 34H310L300 20Z'], ['craie', voile(120, 90)]] },
  Chefchaouen: { soleil: [300, 34], icone: 'montagnes', plans: [['trait', 'M0 120V70L60 24L110 62L170 14L240 66L290 40L360 80V120Z'], ['bleu', `${tour(40, 72, 50)}${tour(96, 60, 44)}${tour(146, 78, 56)}${tour(208, 64, 46)}${tour(262, 80, 54)}`], ['craie', `${arche(56, 98)}${arche(108, 90)}${arche(164, 102)}${arche(222, 94)}${arche(280, 104)}`], ['vert', 'M0 120V104Q180 118 360 100V120Z']] },
  'Fès': { soleil: [54, 36], icone: 'mosquee', plans: [['trait', 'M0 120V80Q90 50 180 74T360 62V120Z'], ['vert', `${creneaux(0, 360, 82)}`], ['bleu', minaret(238, 48)], ['craie', `${arche(60, 100)}${arche(100, 100)}${arche(140, 100)}${arche(290, 100)}`], ['soleil', 'M244 66H254V80H244Z']] },
  Rabat: { soleil: [304, 34], icone: 'tour', plans: [['trait', tour(130, 40, 54)], ['vert', creneaux(0, 230, 78)], ['craie', `${arche(148, 74)}${arche(40, 100)}${arche(90, 100)}`], ['bleu', 'M200 120Q250 88 360 92V120Z'], ['craie', voile(290, 98)]] },
  Casablanca: { soleil: [120, 36], icone: 'immeubles', plans: [['trait', `${tour(10, 58, 34)}${tour(48, 40, 26)}${tour(80, 66, 40)}${tour(300, 52, 30)}${tour(334, 68, 26)}`], ['vert', `M210 120V34H242V120ZM216 34V18H236V34ZM226 2L232 18H220Z${tour(180, 84, 100)}`], ['soleil', 'M218 46H234V62H218Z'], ['bleu', 'M0 100Q30 94 60 100T120 100T180 100T240 100T300 100T360 100V120H0Z'], ['craie', vague(108)]] },
  Marrakech: { soleil: [180, 34], icone: 'palmier', plans: [['trait', 'M0 120V66L50 36L96 62L150 30L214 64L270 34L320 60L360 44V120Z'], ['bleu', minaret(250, 50)], ['vert', creneaux(0, 360, 94)], ['vert', `${palmier(70, 58)}${palmier(120, 70)}`], ['craie', arche(170, 106)]] },
  Essaouira: { soleil: [290, 34], icone: 'voilier', plans: [['bleu', MER], ['craie', vague(100)], ['vert', creneaux(0, 170, 66)], ['vert', creneaux(120, 176, 46)], ['craie', `${arche(30, 96)}${arche(74, 96)}`], ['craie', `${voile(230, 92)}${voile(300, 100)}`]] },
  Agadir: { soleil: [220, 40], icone: 'vagues', plans: [['trait', 'M0 120V52Q60 26 130 70L190 120Z'], ['bleu', MER], ['craie', `${vague(94)}${vague(104)}`], ['soleil', 'M0 120Q110 96 250 120Z'], ['vert', `${palmier(46, 62)}${palmier(320, 58)}`]] },
  Ouarzazate: { soleil: [60, 34], icone: 'cite', plans: [['trait', 'M0 120V74L70 44L150 70L240 36L360 72V120Z'], ['vert', `${creneaux(110, 270, 72)}${creneaux(110, 146, 44)}${creneaux(234, 270, 44)}${creneaux(168, 212, 34)}`], ['craie', `${arche(181, 98)}M122 60H132V70H122ZM246 60H256V70H246ZM184 50H194V62H184Z`], ['bleu', 'M0 120V108Q180 96 360 108V120Z']] },
  Merzouga: { soleil: [250, 40], icone: 'dunes', plans: [['trait', 'M0 120V84Q70 44 140 84T300 74T360 60V120Z'], ['soleil', 'M0 120V104Q100 48 180 96T360 88V120Z'], ['vert', 'M0 120Q120 76 210 110T360 104V120Z'], ['craie', 'M60 26L63 33L70 36L63 39L60 46L57 39L50 36L57 33ZM130 14L132 19L137 21L132 23L130 28L128 23L123 21L128 19Z']] },
};

export function Paysage({ etape }: { etape: Etape }) {
  const { soleil: [x, y], plans } = SCENES[etape];
  return (
    <svg aria-hidden="true" viewBox="0 0 360 120" className="block w-full bg-vide">
      <circle cx={x} cy={y} r="17" className="fill-soleil" />
      {plans.map(([couleur, d], i) => <path key={i} d={d} className={REMPLIR[couleur]} />)}
    </svg>
  );
}

/** Tampon du carnet : une étoile de zellige autour de l'emblème de l'étape. `obtenu` faux : simple contour. */
export function Tampon({ etape, obtenu }: { etape: Etape; obtenu: boolean }) {
  return (
    <span className={`relative grid size-24 shrink-0 -rotate-6 place-items-center ${obtenu ? 'text-action' : 'text-contour'}`}>
      <svg aria-hidden="true" viewBox="-104 -104 208 208" className="absolute inset-0 size-full fill-none stroke-current">
        <path d={ETOILE_MOTIF} strokeWidth="5" strokeDasharray={obtenu ? undefined : '10 9'} strokeLinejoin="round" />
        {obtenu && <circle r="58" strokeWidth="3" />}
      </svg>
      <Icone nom={SCENES[etape].icone} taille="grande" />
      <span className="sr-only">{obtenu ? `Tampon de ${etape}` : 'Tampon à obtenir'}</span>
    </span>
  );
}
