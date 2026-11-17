package com.thesmartnoob880.genindustry_bees.recipe;
import com.thesmartnoob880.genindustry_bees.item.IGeneticHolder;
import com.mojang.serialization.MapCodec;
import net.minecraft.network.RegistryFriendlyByteBuf;
import net.minecraft.network.codec.StreamCodec;
import net.minecraft.world.item.ItemStackTemplate;
import net.minecraft.world.item.crafting.*;
import net.minecraft.world.level.Level;
public class GeneWipingFurnaceRecipe extends SmeltingRecipe {
    public static final MapCodec<GeneWipingFurnaceRecipe> CODEC=com.mojang.serialization.codecs.RecordCodecBuilder.mapCodec(i->i.group(
        Recipe.CommonInfo.MAP_CODEC.forGetter((GeneWipingFurnaceRecipe o)->o.commonInfo),
        AbstractCookingRecipe.CookingBookInfo.MAP_CODEC.forGetter((GeneWipingFurnaceRecipe o)->o.bookInfo),
        Ingredient.CODEC.fieldOf("ingredient").forGetter(GeneWipingFurnaceRecipe::input),
        ItemStackTemplate.CODEC.fieldOf("result").forGetter(GeneWipingFurnaceRecipe::result),
        com.mojang.serialization.Codec.FLOAT.optionalFieldOf("experience",0.0F).forGetter(GeneWipingFurnaceRecipe::experience),
        com.mojang.serialization.Codec.INT.optionalFieldOf("cookingtime",200).forGetter(GeneWipingFurnaceRecipe::cookingTime)
    ).apply(i,GeneWipingFurnaceRecipe::new));
    public static final StreamCodec<RegistryFriendlyByteBuf,GeneWipingFurnaceRecipe> STREAM_CODEC=cookingStreamCodec(GeneWipingFurnaceRecipe::new);
    public GeneWipingFurnaceRecipe(Recipe.CommonInfo common,AbstractCookingRecipe.CookingBookInfo book,Ingredient ingredient,ItemStackTemplate result,float experience,int cookingTime){super(common,book,ingredient,result,experience,cookingTime);}
    @Override public boolean matches(SingleRecipeInput input,Level level){
        return super.matches(input,level)&&input.item().getItem() instanceof IGeneticHolder holder&&holder.hasGeneticData(input.item());
    }
    @Override @SuppressWarnings({"unchecked","rawtypes"}) public RecipeSerializer<SmeltingRecipe> getSerializer(){return (RecipeSerializer)modRecipes.FURNACE_RECYCLING.get();}
}
