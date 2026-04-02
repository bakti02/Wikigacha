# WikiGacha Full-Stack MVP

Implementasi awal game **WikiGacha** dengan FastAPI + React.

## Fitur Utama
- Gacha 5 kartu/pack dengan **pity system 10 pack** (garansi Rare+).
- Reset 10 pack harian (UTC) + recovery 1 pack tiap 10 menit.
- Gold pack flag setiap 10 pack.
- Integrasi Wikipedia API + Wikimedia Pageviews API dengan Redis caching.
- Battle mode basic (single/team engine), collection endpoint, achievement-ready schema.
- Ads endpoint: reward ads dengan cooldown 20 detik + limit harian.
- Frontend gacha opener + card flip animation (Framer Motion), reward ad CTA, banner ad.

## Menjalankan
```bash
docker compose up --build
```

Backend: http://localhost:8000/docs  
Frontend: http://localhost:5173

## Testing
```bash
cd backend
python -m pytest -q
```
