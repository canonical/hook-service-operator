# Changelog

## [1.4.0](https://github.com/canonical/hook-service-operator/compare/v1.3.0...v1.4.0) (2026-12-07)


### Features

* add grpc-route traefik integration ([a1a6475](https://github.com/canonical/hook-service-operator/commit/a1a64759a3190485a54d0a539090e3b876683ba7))
* upgrade hook-service workload to v1.4.0 and migrate tenant-service to gRPC ([2c5feac](https://github.com/canonical/hook-service-operator/commit/2c5feac3e3e11f66a3898af4cac98a600be0e618))


### Bug Fixes

* ask for the actions' token through the workload's proxy ([88d9d00](https://github.com/canonical/hook-service-operator/commit/88d9d004fb97ac4ab9e0a397f98268af5b47ac1a))
* ask for the actions' token through the workload's proxy ([#226](https://github.com/canonical/hook-service-operator/issues/226)) ([ba4852f](https://github.com/canonical/hook-service-operator/commit/ba4852fa7142869c3329fe202071374b5fc97a00))
* **ci:** grant pull-requests write permission to terraform workflow ([b51e237](https://github.com/canonical/hook-service-operator/commit/b51e2375250801619f5e1148f553e07d1c2b887a))
* **deps:** update dependency cosl to ~=1.12.0 ([5e1bde9](https://github.com/canonical/hook-service-operator/commit/5e1bde9cc661039fd81b4f5021acef74281b01eb))
* **deps:** update dependency cosl to ~=1.12.0 ([#256](https://github.com/canonical/hook-service-operator/issues/256)) ([13b29a8](https://github.com/canonical/hook-service-operator/commit/13b29a89fca24c7704f02e737a0812e0275f04e0))
* **deps:** update dependency pydantic to ~=2.14.0 ([4c33459](https://github.com/canonical/hook-service-operator/commit/4c334595a06b04d0618d3b128c5e8c7c494b7d92))
* **deps:** update dependency pydantic to ~=2.14.0 ([#218](https://github.com/canonical/hook-service-operator/issues/218)) ([14cf533](https://github.com/canonical/hook-service-operator/commit/14cf533c8db4f17cad71a52b77e2fe477a125592))
* drop redundant grpc-route on.ready observer ([bebc0a5](https://github.com/canonical/hook-service-operator/commit/bebc0a5480e7eb4c14a7eee934d71d4faa218397))
* reconcile on update-status ([eb0adc7](https://github.com/canonical/hook-service-operator/commit/eb0adc73ef7f23ff3a5e779502230dbc9c265568))
* reconcile on update-status ([#261](https://github.com/canonical/hook-service-operator/issues/261)) ([74023bf](https://github.com/canonical/hook-service-operator/commit/74023bf838dc566237ae3cc6dafd4d3d0b1b8894))
* require the openfga integration only when authorization is enabled ([74b6a8f](https://github.com/canonical/hook-service-operator/commit/74b6a8f93326cb446b0e1c9eeaed70b7995d7eaf))
* require the openfga integration only when authorization is enabled ([#213](https://github.com/canonical/hook-service-operator/issues/213)) ([a0721d9](https://github.com/canonical/hook-service-operator/commit/a0721d9514464286982044c8a71778624a5c69bc))

## [1.3.0](https://github.com/canonical/hook-service-operator/compare/v1.2.0...v1.3.0) (2026-10-07)


### Features

* expose gRPC port and configure GRPC_PORT env var ([f6ba1cd](https://github.com/canonical/hook-service-operator/commit/f6ba1cda33cccec4d7d2dd6ed4eabde5c7cafc29))
* expose gRPC port and configure GRPC_PORT env var ([#217](https://github.com/canonical/hook-service-operator/issues/217)) ([4cbc4cd](https://github.com/canonical/hook-service-operator/commit/4cbc4cdfa1fd2597c609e2845ae9b9a3d7aa9b02))


### Bug Fixes

* **deps:** update dependency cosl to ~=1.10.2 ([50c6a9e](https://github.com/canonical/hook-service-operator/commit/50c6a9e9753dff9a6e9b8bebda211be56ec56ee5))
* **deps:** update dependency cosl to ~=1.10.2 ([#174](https://github.com/canonical/hook-service-operator/issues/174)) ([eed866d](https://github.com/canonical/hook-service-operator/commit/eed866d16d2d336cbd9cbadaa548967c4240c704))
* **deps:** update dependency cosl to ~=1.11.0 ([d21d91e](https://github.com/canonical/hook-service-operator/commit/d21d91ebad565c605759b518009a17a6cd6efc23))
* **deps:** update dependency cosl to ~=1.11.0 ([#211](https://github.com/canonical/hook-service-operator/issues/211)) ([54f9a63](https://github.com/canonical/hook-service-operator/commit/54f9a63ad47ea54805ee3be68a3b196c31541b65))
* **deps:** update dependency lightkube to ~=0.22.0 ([1e0b4e2](https://github.com/canonical/hook-service-operator/commit/1e0b4e29e7319060bc7d607d1d9bd4128d0e23f4))
* **deps:** update dependency lightkube to ~=0.22.0 ([#175](https://github.com/canonical/hook-service-operator/issues/175)) ([a669588](https://github.com/canonical/hook-service-operator/commit/a6695889a37fd5ebae0dbe31b2f77f45a0c1f424))
* **deps:** update dependency lightkube to v1 ([ebc9ca3](https://github.com/canonical/hook-service-operator/commit/ebc9ca38231c6839650355e87052768e6316e5ec))
* **deps:** update dependency lightkube to v1 ([#183](https://github.com/canonical/hook-service-operator/issues/183)) ([7637483](https://github.com/canonical/hook-service-operator/commit/7637483741cf1b0d6d3787c60eb4801b6a6114b8))
* **deps:** update dependency lightkube-models to ~=1.36.3.8 ([0974419](https://github.com/canonical/hook-service-operator/commit/09744199845fa5ea955f7baf14c553cfeb562947))
* **deps:** update dependency lightkube-models to ~=1.36.3.8 ([#177](https://github.com/canonical/hook-service-operator/issues/177)) ([72ee62c](https://github.com/canonical/hook-service-operator/commit/72ee62ca8aecbf67cf43385597b5b3bea84d0984))
* **deps:** update dependency lightkube-models to ~=1.37.0.8 ([fe41957](https://github.com/canonical/hook-service-operator/commit/fe41957219910f39d2f8764af859a82682f8d6cc))
* **deps:** update dependency lightkube-models to ~=1.37.0.8 ([#195](https://github.com/canonical/hook-service-operator/issues/195)) ([19c457e](https://github.com/canonical/hook-service-operator/commit/19c457e760cd22a40edef6afd74826cb6f65b811))

## [1.2.0](https://github.com/canonical/hook-service-operator/compare/v1.1.1...v1.2.0) (2026-06-18)


### Features

* add flag to prefer in-cluster URLs to cross-cluster when internal-route is enabled ([44d8150](https://github.com/canonical/hook-service-operator/commit/44d8150ccdc4655337d1fb401a7fdefb01e82820))


### Bug Fixes

* bump version, enhance actions ([6e31fa9](https://github.com/canonical/hook-service-operator/commit/6e31fa95711e865faa63a8068be42c1c03f1916b))

## [1.1.1](https://github.com/canonical/hook-service-operator/compare/v1.1.0...v1.1.1) (2026-05-29)


### Bug Fixes

* downgrade tf version ([4077e85](https://github.com/canonical/hook-service-operator/commit/4077e8521bb11b835bbf924a23dc0cfd85d13dcc))

## [1.1.0](https://github.com/canonical/hook-service-operator/compare/v1.0.8...v1.1.0) (2026-05-28)


### Features

* add importer action ([26e6c68](https://github.com/canonical/hook-service-operator/commit/26e6c683bc8af292d001b43e76e4c7f777dd54e1))
* remove salesforce dependency ([91f51db](https://github.com/canonical/hook-service-operator/commit/91f51db1740787aaebb76079fd17266cd176cfe3))
* upgrade to use v1.2.0 hook service image ([8d34df8](https://github.com/canonical/hook-service-operator/commit/8d34df81597ad00b0dcbe37448e5a74a05eca325))


### Bug Fixes

* fix lib path ([0ce1f5d](https://github.com/canonical/hook-service-operator/commit/0ce1f5d90876558165e9f0f3e6a2af8433ffd810))
* integrate with tenant service ([b2d1ba7](https://github.com/canonical/hook-service-operator/commit/b2d1ba7ccd12539073a8b14ee8ee426b555758c4))
* remove salesforce from tf module ([1c0a119](https://github.com/canonical/hook-service-operator/commit/1c0a119ffafd966d083f384265d16caa8353698e))

## [1.0.8](https://github.com/canonical/hook-service-operator/compare/v1.0.7...v1.0.8) (2026-02-27)


### Bug Fixes

* enable flag to disable authorization ([10b0b30](https://github.com/canonical/hook-service-operator/commit/10b0b30c897d43933fd67acc3ffea82bdf2344a7))
* make openfga optional ([7d33408](https://github.com/canonical/hook-service-operator/commit/7d33408f244c2c9dc7562931623e4973196b527c))

## [1.0.7](https://github.com/canonical/hook-service-operator/compare/v1.0.6...v1.0.7) (2026-02-05)


### Bug Fixes

* add certificate transfer integration ([43fb5d0](https://github.com/canonical/hook-service-operator/commit/43fb5d07653284e357f2a8eedfdb2d3ec01d903f))
* add HTTP client helper ([c9c4fd1](https://github.com/canonical/hook-service-operator/commit/c9c4fd18b4ad4112d36b0701d9fac8d12c845cae))
* add OAuth integration and action ([ea3f25d](https://github.com/canonical/hook-service-operator/commit/ea3f25dfa0db8eba742d65a00666e73c8cce6efd))

## [1.0.6](https://github.com/canonical/hook-service-operator/compare/v1.0.5...v1.0.6) (2025-12-19)


### Bug Fixes

* fix openfga integration ([1a3eadf](https://github.com/canonical/hook-service-operator/commit/1a3eadf2ff667c1de0ee39b771416ec8f175f27f))

## [1.0.5](https://github.com/canonical/hook-service-operator/compare/v1.0.4...v1.0.5) (2025-12-18)


### Bug Fixes

* add openfga integration ([cb66e99](https://github.com/canonical/hook-service-operator/commit/cb66e99b3df4b66729a3dad441fbdede8504ea68))
* fix status calculation ([556687d](https://github.com/canonical/hook-service-operator/commit/556687d6a7f862e0d7dd87ae45c14883e26ec8cb))

## [1.0.4](https://github.com/canonical/hook-service-operator/compare/v1.0.3...v1.0.4) (2025-12-12)


### Bug Fixes

* add database integration ([4b9ab01](https://github.com/canonical/hook-service-operator/commit/4b9ab0156812771a7f68e4aa8c19ceca216e0046))
* add internal route ([34974df](https://github.com/canonical/hook-service-operator/commit/34974df942a6ca0edccf919eb84ead827c4627ea))
* update charm dependent libs ([2f4da4a](https://github.com/canonical/hook-service-operator/commit/2f4da4a386e88c517c4a4982d824c5811b261437))

## [1.0.3](https://github.com/canonical/hook-service-operator/compare/v1.0.2...v1.0.3) (2025-12-02)


### Bug Fixes

* upgrade to use juju tf 1.0 ([9c5a50c](https://github.com/canonical/hook-service-operator/commit/9c5a50c08c90ff0fb299a96f999d11e6fde61b71))

## [1.0.2](https://github.com/canonical/hook-service-operator/compare/v1.0.1...v1.0.2) (2025-11-12)


### Bug Fixes

* check service status before setting status ([dfd3edc](https://github.com/canonical/hook-service-operator/commit/dfd3edc82d784fd4eef22aa5e2b1a56f9a90be97))
* check service status before setting status ([d26a713](https://github.com/canonical/hook-service-operator/commit/d26a7139fb0066c43a5683b0100415d37b22db2f))
* do not set status in event handler ([01f064e](https://github.com/canonical/hook-service-operator/commit/01f064e62e7b864bd58f33f09607189a4de2f836))
* don't restart service if config didn't change ([f58c8c4](https://github.com/canonical/hook-service-operator/commit/f58c8c4991137d384b0dc495cca19f28c4f18719))
* update charm dependent libs ([f9ba99b](https://github.com/canonical/hook-service-operator/commit/f9ba99bd72571972ac924543dc0e09b406bf9764))
* update charm dependent libs ([cd45630](https://github.com/canonical/hook-service-operator/commit/cd45630d3d746b9f5b858afef51ae7a5eb40cb7c))

## [1.0.1](https://github.com/canonical/hook-service-operator/compare/v1.0.0...v1.0.1) (2025-06-30)


### Bug Fixes

* add terraform plan ([3dedfc4](https://github.com/canonical/hook-service-operator/commit/3dedfc4be669b7f09d2a5bd3634234f762b7837b))

## 1.0.0 (2025-06-30)


### Bug Fixes

* add alerts/dashboard ([f66a671](https://github.com/canonical/hook-service-operator/commit/f66a671abcd1d85b979826966264a8f77726dce8))
* add charm logic ([7e27a63](https://github.com/canonical/hook-service-operator/commit/7e27a63105c454507aad726d4e068dbfe403c909))
* add hydra token hook integration ([c64643a](https://github.com/canonical/hook-service-operator/commit/c64643a86113be98dd8b153863d7673d9ee4c7e2))
