import numpy as np
from xai_commun import m, CAS
p = lambda d: m.predict_proba(d)[0, 1]
print('situation reelle       : P =', round(p(CAS), 3))
print('meme paiement de jour  : P =', round(p(CAS.assign(nuit=0)), 3))
v = next((v for v in np.arange(1800, 0, -10) if p(CAS.assign(montant=float(v))) < 0.5), None)
print(f'montant <= {v} MAD      : P =', round(p(CAS.assign(montant=float(v))), 3)) if v else print('montant : jamais sous 0.5')
a = next((a for a in range(30, 121) if p(CAS.assign(anciennete=a)) < 0.5), None)
print(f'anciennete >= {a} mois  : P =', round(p(CAS.assign(anciennete=a)), 3)) if a else print('anciennete : jamais sous 0.5 avant 120 mois')
