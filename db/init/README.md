# db/init

Scripts SQL que o MySQL do Docker executa automaticamente, mas só na primeira vez, quando o volume está vazio.

Aqui fica o script de criação das tabelas.

Para reaplicar depois de alterar um script:

```bash
docker compose down -v
docker compose up -d
```

Atenção: `-v` apaga os dados, por isso é preciso voltar a correr a carga (pasta `cleaning`).
