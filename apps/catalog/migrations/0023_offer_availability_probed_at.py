from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [("catalog", "0022_owner_supplied_affiliate_source")]
    operations = [
        migrations.AddField(
            model_name="offer", name="availability_probed_at",
            field=models.DateTimeField(null=True, blank=True, editable=False),
        ),
    ]
