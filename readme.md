# 🔐 Django OTP Authentication System

Un système d'authentification OTP développé avec Django permettant :

* Inscription d'un utilisateur
* Génération automatique d'un code OTP
* Envoi du code OTP par email
* Vérification du code OTP
* Activation du compte après validation
* Connexion automatique de l'utilisateur
* Redirection vers un tableau de bord sécurisé

---

## 🚀 Fonctionnalités

### Inscription

L'utilisateur renseigne :

* Nom d'utilisateur
* Adresse email
* Mot de passe

Lors de l'inscription :

* Le compte est créé avec `is_active=False`
* Un code OTP est généré
* Le code OTP est enregistré en base de données
* Le code est envoyé par email
* L'identifiant utilisateur est stocké dans la session

---

### Vérification OTP

L'utilisateur saisit le code reçu par email.

Le système :

* Vérifie l'existence du code OTP
* Vérifie sa validité
* Active le compte utilisateur
* Connecte automatiquement l'utilisateur
* Supprime les données temporaires de session

---

### Tableau de bord

Après validation du code OTP :

* L'utilisateur est authentifié
* Il est redirigé vers son tableau de bord

---

## 🛠 Technologies utilisées

* Python
* Django
* SQLite
* SMTP Gmail
* Tailwind CSS

---

## 📂 Structure du projet

```text
project/
│
├── authentication/
│   ├── models.py
│   ├── views.py
│   ├── forms.py
│   ├── otp.py
│   └── templates/
│
├── config/
│   ├── settings.py
│   ├── urls.py
│
└── manage.py
```

---

## ⚙️ Configuration Email

Ajouter dans `settings.py` :

```python
EMAIL_BACKEND = "django.core.mail.backends.smtp.EmailBackend"

EMAIL_HOST = "smtp.gmail.com"
EMAIL_PORT = 587

EMAIL_USE_TLS = True

EMAIL_HOST_USER = "votre_email@gmail.com"
EMAIL_HOST_PASSWORD = "votre_mot_de_passe_application"

DEFAULT_FROM_EMAIL = EMAIL_HOST_USER
```

⚠️ Utiliser un mot de passe d'application Gmail et non votre mot de passe principal.

---

## 📦 Installation

### Cloner le projet

```bash
git clone https://github.com/votre-compte/django-otp-authentication.git

cd django-otp-authentication
```

### Créer un environnement virtuel

```bash
python -m venv venv
```

### Activer l'environnement

Windows :

```bash
venv\Scripts\activate
```

Linux/Mac :

```bash
source venv/bin/activate
```

### Installer les dépendances

```bash
pip install -r requirements.txt
```

### Appliquer les migrations

```bash
python manage.py makemigrations

python manage.py migrate
```

### Lancer le serveur

```bash
python manage.py runserver
```

---

## 🔄 Flux de fonctionnement

```text
Utilisateur
      │
      ▼
Inscription
      │
      ▼
Création du compte (is_active=False)
      │
      ▼
Génération OTP
      │
      ▼
Envoi Email
      │
      ▼
Page de vérification OTP
      │
      ▼
Validation OTP
      │
      ▼
Activation du compte
      │
      ▼
Connexion automatique
      │
      ▼
Dashboard
```

---

## 📌 Sécurité

* Les mots de passe sont hashés avec Django.
* Les utilisateurs ne peuvent pas se connecter avant validation de l'OTP.
* Les OTP sont liés à un utilisateur spécifique.
* Les informations temporaires sont stockées dans la session.

---

## 👨‍💻 Auteur

Projet réalisé avec Django pour l'apprentissage et l'implémentation d'un système d'authentification OTP professionnel.
