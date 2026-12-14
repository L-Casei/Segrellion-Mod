# Add light only on the two narrow inlay surfaces. The complete opaque model
# uses the standard portrait material and supplies depth, lighting and shadows.
Includes = {
    "cw/pdxmesh_blendshapes.fxh"
    "cw/pdxmesh.fxh"
    "cw/utility.fxh"
    "cw/shadow.fxh"
    "cw/camera.fxh"
    "cw/alpha_to_coverage.fxh"
    "jomini/jomini_lighting.fxh"
    "jomini/shader_utility.fxh"
    "constants.fxh"
}

VertexStruct IAF_ICE_VARYINGS
{
    float4 Position : PDX_POSITION;
    float2 AtlasUV : TEXCOORD0;
};

VertexShader = {
    MainCode IAF_IceVertex
    {
        Input = "VS_INPUT_PDXMESHSTANDARD"
        Output = "IAF_ICE_VARYINGS"
        Code
        [[
            PDX_MAIN
            {
                VS_OUTPUT_PDXMESH transformed = PdxMeshVertexShaderStandard( Input );
                IAF_ICE_VARYINGS result;
                result.Position = transformed.Position;
                result.AtlasUV = transformed.UV0;
                return result;
            }
        ]]
    }
}

PixelShader = {
    TextureSampler IceMap
    {
        Index = 0
        MagFilter = "Linear"
        MinFilter = "Linear"
        MipFilter = "Linear"
        SampleModeU = "Clamp"
        SampleModeV = "Clamp"
    }
    VertexStruct IAF_ICE_TARGETS
    {
        float4 Color : PDX_COLOR0;
        float4 Occlusion : PDX_COLOR1;
    };
    MainCode IAF_IceLight
    {
        Input = "IAF_ICE_VARYINGS"
        Output = "IAF_ICE_TARGETS"
        Code
        [[
            PDX_MAIN
            {
                IAF_ICE_TARGETS result;
                float veins = PdxTex2D( IceMap, Input.AtlasUV ).r;
                // Keep filtered texels off the silver borders at distant mip levels.
                float center = saturate( ( 0.49f - abs( Input.AtlasUV.x - 0.5f ) ) * 20.0f );
                #ifdef IAF_AWAKENED
                    float3 emission = float3( 0.46f, 2.45f, 4.0f ) * veins;
                #elif defined( IAF_INACTIVE )
                    float3 emission = vec3( 0.0f );
                #else
                    float3 emission = float3( 0.012f, 0.165f, 0.40f ) * veins;
                #endif
                result.Color = float4( emission * center, 0.0f );
                result.Occlusion = vec4( 0.0f );
                return result;
            }
        ]]
    }
}

BlendState IAF_IceAdd
{
    BlendEnable = yes
    SourceBlend = "ONE"
    DestBlend = "ONE"
    SourceAlpha = "ZERO"
    DestAlpha = "ONE"
    WriteMask = "RED|GREEN|BLUE"
}

DepthStencilState IAF_IceReadDepth
{
    DepthWriteEnable = no
}

Effect iaf_ice_inlay
{
    VertexShader = "IAF_IceVertex"
    PixelShader = "IAF_IceLight"
    BlendState = "IAF_IceAdd"
    DepthStencilState = "IAF_IceReadDepth"
    Defines = { "PDX_MESH_BLENDSHAPES" }
}

Effect iaf_ice_inlay_awakened
{
    VertexShader = "IAF_IceVertex"
    PixelShader = "IAF_IceLight"
    BlendState = "IAF_IceAdd"
    DepthStencilState = "IAF_IceReadDepth"
    Defines = { "PDX_MESH_BLENDSHAPES" "IAF_AWAKENED" }
}

Effect iaf_ice_inlay_inactive
{
    VertexShader = "IAF_IceVertex"
    PixelShader = "IAF_IceLight"
    BlendState = "IAF_IceAdd"
    DepthStencilState = "IAF_IceReadDepth"
    Defines = { "PDX_MESH_BLENDSHAPES" "IAF_INACTIVE" }
}
