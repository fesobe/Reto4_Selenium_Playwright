package com.saucedemo.steps;

import com.saucedemo.pages.CartPage;
import com.saucedemo.pages.CatalogoPage;
import com.saucedemo.utils.DriverFactory;
import io.cucumber.java.After;
import io.cucumber.java.en.And;
import io.cucumber.java.en.Given;
import io.cucumber.java.en.When;
import org.openqa.selenium.WebDriver;

//import static org.junit.jupiter.api.Assertions.*;

public class AddToCartSteps {

    private static final String BASE_URL = "https://www.demoblaze.com/";

    private WebDriver driver;
    private CatalogoPage catalogopage;
    private CartPage cartpage;

    @Given("que estoy en la pagina del producto {string}")
    public void queEstoyEnLaPaginaDelProducto(String nombreProducto) {
        driver = DriverFactory.getDriver();
        driver.get(BASE_URL);
    }

    @Given("que estoy en el catalogo de productos") 
    public void queEstoyEnElCatalogoDeProductos() {
        driver = DriverFactory.getDriver();
        catalogopage = new CatalogoPage(driver);
        catalogopage.navegar_catalogo();
    }    

    @When("hago clic en el producto {string}")
    public void hagoClickEnElProducto(String producto) {
        catalogopage.click_producto(producto);
        //productPage = new ProductPage(driver);
    }    

    @When("agrego el producto al carrito")
    public void agregoElProductoAlCarrito() {
        catalogopage.clickAddToCart();
    }

    @Given("que estoy en el carrito de compras") 
    public void queEstoyEnElCarritoDeCompras() {
        driver = DriverFactory.getDriver();
        cartpage = new CartPage(driver);
        cartpage.navegar_al_carrito();
    }

    @When("hago clic en el boton Place Order")
    public void hagoClicEnElBotonPlaceOrder() {
        cartpage.iniciar_place_order();
    }

    @And("completo el formulario de compra")
    public void completoElFormularioDeCompra(){
        cartpage.completar_formulario_compra("Pedro Galese", "Perú", "Arequipa", "4555-1234-5678-9012", "06", "2026");
    }

    @And("presionar el boton de compra Purchase")
    public void presionarElBotonDeCompraPurchase(){
        cartpage.confirmar_compra();
    }



    /*
    @Then("el producto {string} debe aparecer en el carrito")
    public void elProductoDebeAparecerEnElCarrito(String nombreProducto) {
        cartPage.navigateToCart();
        boolean estaEnCarrito = cartPage.isProductInCart(nombreProducto);
        assertTrue(estaEnCarrito,
            "El producto '" + nombreProducto + "' no se encontro en el carrito");
    }*/

    @After
    public void cerrarNavegador() {
        DriverFactory.quitDriver();
    }
}
