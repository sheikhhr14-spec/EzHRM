## ⚠️ This repository has moved

The official image is now **[`ezhrm/ezhrm-hr`](https://hub.docker.com/r/ezhrm/ezhrm-hr)**.

This mirror still receives every stable release, so existing `docker pull ezhrm/ezhrm` deployments keep working — nothing breaks today. But new tags, documentation and support all target `ezhrm/ezhrm-hr` first.

**To switch,** change the image name in your compose file or deployment:

```diff
- image: ezhrm/ezhrm:latest
+ image: ezhrm/ezhrm-hr:latest
```

Both names are built from the same commit and are byte-identical. The examples below use the new name.

> **Following an older guide?** The instruction to run `ezhrm/ezhrm:1.4` with `manage.py runserver` is obsolete — it pins a January 2026 image and uses Django's development server, which is not suitable for production. Use the Docker Compose setup below.
