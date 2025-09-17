from .base import *


class Products(ListableApiResource, CreateableApiResource,
               UpdateableApiResource, DeleteableApiResource,
               CollectionDeleteableApiResource, CountableApiResource):
    resource_name = 'products'

    def configurable_fields(self, id=None):
        if id:
            return ProductConfigurableFields.get(self.id, id, connection=self._connection)
        else:
            return ProductConfigurableFields.all(self.id, connection=self._connection)

    def custom_fields(self, id=None):
        if id:
            return ProductCustomFields.get(self.id, id, connection=self._connection)
        else:
            return ProductCustomFields.all(self.id, connection=self._connection)

    def discount_rules(self, id=None):
        if id:
            return ProductDiscountRules.get(self.id, id, connection=self._connection)
        else:
            return ProductDiscountRules.all(self.id, connection=self._connection)

    def images(self, id=None):
        if id:
            return ProductImages.get(self.id, id, connection=self._connection)
        else:
            return ProductImages.all(self.id, connection=self._connection)

    def options(self, id=None):
        if id:
            return ProductOptions.get(self.id, id, connection=self._connection)
        else:
            return ProductOptions.all(self.id, connection=self._connection)

    def reviews(self, id=None):
        if id:
            return ProductReviews.get(self.id, id, connection=self._connection)
        else:
            return ProductReviews.all(self.id, connection=self._connection)

    def rules(self, id=None):
        if id:
            return ProductRules.get(self.id, id, connection=self._connection)
        else:
            return ProductRules.all(self.id, connection=self._connection)

    def skus(self, id=None):
        if id:
            return ProductSkus.get(self.id, id, connection=self._connection)
        else:
            return ProductSkus.all(self.id, connection=self._connection)

    def videos(self, id=None):
        if id:
            return ProductVideos.get(self.id, id, connection=self._connection)
        else:
            return ProductVideos.all(self.id, connection=self._connection)

    def google_mappings(self):
        return GoogleProductSearchMappings.all(self.id, connection=self._connection)

    def variants(self, id=None):
        if id:
            return ProductVariants.get(self.id, id, connection=self._connection)
        else:
            return ProductVariants.all(self.id, connection=self._connection)

class ProductConfigurableFields(ListableApiSubResource, DeleteableApiSubResource,
                                CollectionDeleteableApiSubResource, CountableApiSubResource):
    resource_name = 'configurable_fields'
    parent_resource = 'products'
    parent_key = 'product_id'
    count_resource = 'products/configurable_fields'


class ProductCustomFields(ListableApiSubResource, CreateableApiSubResource,
                          UpdateableApiSubResource, DeleteableApiSubResource,
                          CollectionDeleteableApiSubResource, CountableApiSubResource):
    resource_name = 'custom_fields'
    parent_resource = 'products'
    parent_key = 'product_id'
    count_resource = 'products/custom_fields'


class ProductDiscountRules(ListableApiSubResource, CreateableApiSubResource,
                           UpdateableApiSubResource, DeleteableApiSubResource,
                           CollectionDeleteableApiSubResource, CountableApiSubResource):
    resource_name = 'discount_rules'
    parent_resource = 'products'
    parent_key = 'product_id'
    count_resource = 'products/discount_rules'


class ProductImages(ListableApiSubResource, CreateableApiSubResource,
                    UpdateableApiSubResource, DeleteableApiSubResource,
                    CollectionDeleteableApiSubResource, CountableApiSubResource):
    resource_name = 'images'
    parent_resource = 'products'
    parent_key = 'product_id'
    count_resource = 'products/images'


class ProductOptions(ListableApiSubResource):
    resource_name = 'options'
    parent_resource = 'products'
    parent_key = 'product_id'


class ProductReviews(ListableApiSubResource, CreateableApiSubResource,
                   UpdateableApiSubResource, DeleteableApiSubResource,
                   CollectionDeleteableApiSubResource, CountableApiSubResource):
    resource_name = 'reviews'
    parent_resource = 'products'
    parent_key = 'product_id'
    count_resource = 'products/reviews'


class ProductRules(ListableApiSubResource, CreateableApiSubResource,
                   UpdateableApiSubResource, DeleteableApiSubResource,
                   CollectionDeleteableApiSubResource, CountableApiSubResource):
    resource_name = 'rules'
    parent_resource = 'products'
    parent_key = 'product_id'
    count_resource = 'products/rules'


class ProductSkus(ListableApiSubResource, CreateableApiSubResource,
                  UpdateableApiSubResource, DeleteableApiSubResource,
                  CollectionDeleteableApiSubResource, CountableApiSubResource):
    resource_name = 'skus'
    parent_resource = 'products'
    parent_key = 'product_id'
    count_resource = 'products/skus'


class ProductVideos(ListableApiSubResource, CountableApiSubResource, 
                    CreateableApiSubResource, DeleteableApiSubResource, 
                    CollectionDeleteableApiSubResource):
    resource_name = 'videos'
    parent_resource = 'products'
    parent_key = 'product_id'
    count_resource = 'products/videos'


class GoogleProductSearchMappings(ListableApiSubResource):
    resource_name = 'googleproductsearch'
    parent_resource = 'products'
    parent_key = 'product_id'


class ProductVariants(ApiSubResource):
    """
    v3 Catalog variants resource
    Endpoints:
      - GET  /v3/catalog/products/{product_id}/variants
      - GET  /v3/catalog/products/{product_id}/variants/{variant_id}
      - POST /v3/catalog/products/{product_id}/variants
      - PUT  /v3/catalog/products/{product_id}/variants/{variant_id}
      - DELETE /v3/catalog/products/{product_id}/variants/{variant_id}
    Responses are wrapped in {'data': ...}; unwrap for callers.
    """

    parent_key = 'product_id'

    @classmethod
    def _v3_path(cls, parentid, id=None):
        base = "v3/catalog/products/{}/variants".format(parentid)
        return base if id is None else base + "/{}".format(id)

    @classmethod
    def all(cls, parentid, connection=None, **params):
        rsp = cls._make_request('GET', cls._v3_path(parentid), connection, params=params)
        items = (rsp or {}).get('data', []) if isinstance(rsp, dict) else (rsp or [])
        return [cls(obj, _connection=connection) for obj in items]

    @classmethod
    def get(cls, parentid, id, connection=None, **params):
        rsp = cls._make_request('GET', cls._v3_path(parentid, id), connection, params=params)
        data = rsp.get('data', rsp) if isinstance(rsp, dict) else rsp
        return cls(data, _connection=connection)

    @classmethod
    def create(cls, parentid, connection=None, **params):
        rsp = cls._make_request('POST', cls._v3_path(parentid), connection, data=params)
        data = rsp.get('data', rsp) if isinstance(rsp, dict) else rsp
        return cls(data, _connection=connection)

    def _update_path_v3(self):
        return self._v3_path(self.parent_id(), self.id)

    def update(self, **updates):
        rsp = self._make_request('PUT', self._update_path_v3(), self._connection, data=updates)
        data = rsp.get('data', rsp) if isinstance(rsp, dict) else rsp
        return self.__class__(data, _connection=self._connection)

    def delete(self):
        return self._make_request('DELETE', self._update_path_v3(), self._connection)
