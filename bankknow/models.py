from django.db import models

class Funcionario(models.Model):
    cod_gestao = models.ImageField(primary_key=True)
    senha_ges = models.CharField(max_length=8)
    tipo = models.CharField(max_length=12)
    nome = models.CharField(max_length=15)
    email = models.CharField( max_length=25)

    def __str__(self):
        return f"{self.cod_gestao} -{self.nome}"
    
class TipoFaq(models.Model):
    id_tipoFaq = models.IntegerField(primary_key=True)

    def __str__(self):
        return f"Tipo{self.id_tipoFaq}"
    
class Faq(models.Model):
    id_faq =models.AutoField(primary_key=True)
    usuario = models.ForeignKey(
        Funcionario,
        on_delete=models.PROTECT,
        related_name="faqs",
        db_column="usuario",
    )
    descricao = models.CharField(max_length=200)
    tipo_faq = models.ForeignKey(
        TipoFaq,
        on_delete=models.PROTECT,
        related_name="faqs",
        db_column="id_tipofaq",
    )
    def __str__(self):
        return f"FAQ{self.id_faq}"
    
class SolucaoFaq(models.Model):
    id_solucao = models.AutoField(primary_key=True)
    faq=models.ForeignKey(
        Faq,
        on_delete=models.CASCADE,
        related_name="solucoes",
        db_column="id_faq",
    )
    video = models.FileField(upload_to="videos/",null=True, blank=True)
    def __str__(self):
        return f"Soulcao{self.id_solucao}"
     