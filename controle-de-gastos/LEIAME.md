# Controle de Gastos (APK)

App de controle de gastos por mês (compras parceladas, contas da casa, iFood e gasto alheio),
com limite definido a cada mês e alerta ao atingir o limite. Os dados ficam salvos no celular.

O APK é gerado automaticamente pelo GitHub Actions (`.github/workflows/apk-controle-de-gastos.yml`).
Depois que o processo terminar, o arquivo `controle-de-gastos.apk` fica na aba **Releases** do repositório
e também na aba **Actions**, dentro do último processo, em **Artifacts**.

Para mudar o app, edite `www/index.html` e envie para a branch `apk-controle-de-gastos`: um novo APK é gerado sozinho.
